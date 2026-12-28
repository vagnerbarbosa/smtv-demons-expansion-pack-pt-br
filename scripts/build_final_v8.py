#!/usr/bin/env python3
"""Gera build/final-v8 a partir da build/final-v7 (validada em jogo 2026-12-27).

Correções de texto autorizadas após a auditoria após a auditoria
(auditoria-155-demonios.md): só DevilProfile e CharacterName mudam;
as outras 19 tabelas são cópia byte a byte da v7. Sem lore inventada:
cada texto novo resume fatos da Megami Tensei Wiki (fontes no
build-info-v8.json / traducoes/correcoes-v8.json). Quem não tem perfil
(Sheeva, Marici, Samyaza, Sobek, Kaiming Shou, Pixie A, Angel 1011,
Lost Name/Tadano "???") fica como está.

Mecânica: reconstrução das entradas alteradas com comprimento livre
(Size em offset_hash-31 = 55+payload), cabeçalho offsets 16/53 e
SerialSize do .uasset recalculados. Nomes mantêm o comprimento do
slot (padding de espaços, como na v4/v7).
"""
import hashlib, json, os, re, shutil, struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
PH = re.compile(r'^(NOT ?USED|.*_ID_\d+.*|.*_NAME_\d+$|DUMMY)', re.I)
real = lambda t: bool(t.strip()) and not PH.match(t.strip())

TABLES = ['CharacterName', 'DevilRace', 'LoadingMess', 'DevilProfile',
          'SkillName', 'SkillHelpMess', 'ItemName', 'ItemHelpMess']
GARDEN = ['GardenSpeechMsg_001_Boy', 'GardenSpeechMsg_002_Young',
          'GardenSpeechMsg_003_Hero', 'GardenSpeechMsg_005_Gentle',
          'GardenSpeechMsg_006_Ijin', 'GardenSpeechMsg_007_Oldman',
          'GardenSpeechMsg_008_Girl', 'GardenSpeechMsg_009_Gal',
          'GardenSpeechMsg_010_Lady', 'GardenSpeechMsg_011_Witch',
          'GardenSpeechMsg_012_Beast', 'GardenSpeechMsg_013_Heeho',
          'GardenSpeechMsg_014_Kaijin']
PAK = {
    'CharacterName': r'Common\CharacterName',
    'DevilRace': r'Common\DevilRace',
    'LoadingMess': r'Common\LoadingMess',
    'DevilProfile': r'Camp\Status\DevilProfile',
    'SkillName': r'Battle\Skill\SkillName',
    'SkillHelpMess': r'Battle\Skill\SkillHelpMess',
    'ItemName': r'Item\ItemName',
    'ItemHelpMess': r'Item\ItemHelpMess',
}
for _g in GARDEN:
    PAK[_g] = 'Garden\\SpeechType\\' + _g
PAK_PREFIX = r'Project\Content\L10N\pt\Blueprints\Gamedata\BinTable' + '\\'

def rel(table, ext, version='build/final-v8'):
    sub = 'GardenSpeech/' if table in GARDEN else ''
    return f'{version}/{sub}{table}.{ext}'

def parse_entries(path, validate_size=True):
    d = open(path, 'rb').read()
    ms = list(PAT.finditer(d))
    entries, prev_end = [], 0
    for m in ms:
        lf = struct.unpack_from('<i', d, m.end())[0]
        payload = abs(lf) * (2 if lf < 0 else 1)
        text_end = m.end() + 4 + payload
        raw = d[m.end() + 4:text_end - (2 if lf < 0 else 1)]
        entries.append({
            'prefix': d[prev_end:m.start()], 'prefix_start': prev_end,
            'hashfield': d[m.start():m.end()], 'hash': m.group(1).decode(),
            'lf': lf, 'payload': payload,
            'text': raw.decode('utf-16-le' if lf < 0 else 'ascii'),
            'textfield': d[m.end():text_end],
        })
        prev_end = text_end
    tail = d[prev_end:]
    if validate_size:
        for e in entries:
            assert struct.unpack_from('<i', e['prefix'],
                                      len(e['prefix']) - 31)[0] == 55 + e['payload'], path
    return d, entries, tail

def encode_text(text):
    """FString: ASCII se couber, senão UTF-16LE (lf negativo)."""
    try:
        raw = text.encode('ascii')
        return struct.pack('<i', len(raw) + 1) + raw + b'\x00'
    except UnicodeEncodeError:
        raw = text.encode('utf-16-le')
        return struct.pack('<i', -(len(text) + 1)) + raw + b'\x00\x00'

def patch_table(table, replacements):
    """replacements: {índice: texto novo}. Reconstrói a .uexp e
    ajusta cabeçalho + SerialSize. Devolve {índice: texto antigo}."""
    _, entries, tail = parse_entries(rel(table, 'uexp'))
    old = {}
    out = bytearray()
    for i, e in enumerate(entries):
        prefix = bytearray(e['prefix'])
        if i in replacements:
            old[i] = e['text']
            textfield = encode_text(replacements[i])
            payload = len(textfield) - 4
            struct.pack_into('<i', prefix, len(prefix) - 31, 55 + payload)
        else:
            textfield = e['textfield']
        out += prefix + e['hashfield'] + textfield
    out += tail
    struct.pack_into('<q', out, 16, len(out) - 49)
    struct.pack_into('<q', out, 53, len(out) - 102)
    old_size = os.path.getsize(rel(table, 'uexp'))
    open(rel(table, 'uexp'), 'wb').write(bytes(out))
    u = bytearray(open(rel(table, 'uasset'), 'rb').read())
    needle = struct.pack('<q', old_size - 4)
    assert u.count(needle) == 1, table
    pos = u.find(needle)
    struct.pack_into('<q', u, pos, len(out) - 4)
    open(rel(table, 'uasset'), 'wb').write(bytes(u))
    return old

def name_map(uasset_path):
    d = open(uasset_path, 'rb').read()
    lf = struct.unpack_from('<i', d, 28)[0]
    pos = 32 + abs(lf) * (2 if lf < 0 else 1) + 4
    count, off = struct.unpack_from('<ii', d, pos)
    out, p = [], off
    for _ in range(count):
        lf = struct.unpack_from('<i', d, p)[0]
        p += 4
        raw = d[p:p + abs(lf) * (2 if lf < 0 else 1)]
        p += len(raw) + 4
        out.append(raw.rstrip(b'\x00').decode(
            'utf-16-le' if lf < 0 else 'ascii', errors='replace'))
    return out

class TagParser:
    """Idêntico ao da v7: consome a .uexp inteira e coleta todo FName."""
    def __init__(self, data, names):
        self.d, self.names, self.fnames = data, names, []

    def fname(self, pos, kind):
        idx, num = struct.unpack_from('<ii', self.d, pos)
        self.fnames.append((pos, idx, num, kind))
        return idx, num

    def name_str(self, idx):
        return self.names[idx] if 0 <= idx < len(self.names) else f'<{idx}>'

    def tag_header(self, pos):
        nidx, _ = self.fname(pos, 'tag_name')
        tidx, _ = self.fname(pos + 8, 'tag_type')
        size, arr = struct.unpack_from('<ii', self.d, pos + 16)
        p, tname, extra = pos + 24, self.name_str(tidx), {}
        if tname == 'StructProperty':
            extra['struct'] = self.fname(p, 'struct_name')
            p += 8 + 16
        elif tname == 'BoolProperty':
            p += 1
        elif tname in ('ByteProperty', 'EnumProperty'):
            extra['enum'] = self.fname(p, 'enum_name')
            p += 8
        elif tname in ('ArrayProperty', 'SetProperty'):
            extra['inner'] = self.fname(p, 'inner_type')
            p += 8
        elif tname == 'MapProperty':
            extra['inner'] = self.fname(p, 'inner_type')
            extra['value_type'] = self.fname(p + 8, 'value_type')
            p += 16
        has_guid = self.d[p]
        p += 1 + (16 if has_guid else 0)
        return {'name': self.name_str(nidx), 'type': tname, 'size': size,
                'arr': arr, 'extra': extra}, p

    def props(self, pos, end):
        while True:
            assert pos + 8 <= end, (pos, end)
            nidx, _ = self.fname(pos, 'tag_name')
            if self.name_str(nidx) == 'None':
                return pos + 8
            self.fnames.pop()
            tag, vpos = self.tag_header(pos)
            vend = vpos + tag['size']
            assert vend <= end, (tag, pos, vend, end)
            self.value(tag, vpos, vend)
            pos = vend

    def value(self, tag, vpos, vend):
        t = tag['type']
        if t == 'StructProperty':
            assert self.props(vpos, vend) == vend, tag
        elif t == 'ArrayProperty':
            count = struct.unpack_from('<i', self.d, vpos)[0]
            if self.name_str(tag['extra']['inner'][0]) == 'StructProperty':
                itag, p = self.tag_header(vpos + 4)
                assert itag['type'] == 'StructProperty', itag
                for _ in range(count):
                    p = self.props(p, vend)
                assert p == vend, (tag, count, p, vend)
        elif t == 'NameProperty':
            assert tag['size'] == 8, tag
            self.fname(vpos, 'name_value')
        elif t == 'SoftObjectProperty':
            self.fname(vpos, 'soft_object_path')

    def run(self):
        end = self.props(0, len(self.d) - 8)
        assert end == len(self.d) - 8, (end, len(self.d))
        assert self.d[end:] == b'\x00\x00\x00\x00\xc1\x83\x2a\x9e'
        return self.fnames

# ---------------- correções ----------------
# Fontes (Megami Tensei Wiki) registradas em traducoes/correcoes-v8.json.
PROFILE_FIXES = {
    # Perfil era o compêndio do Satan; Helel = forma angelical de
    # Lucifer na série Persona, "estrela da manhã" / portador da luz.
    18: ("A forma angelical de Lúcifer, como é chamado na série Persona.\n\n"
         "Seu nome, do hebraico \"helel\", é associado à estrela da manhã, "
         "e Lúcifer significa \"aquele que traz a luz\". Antes o mais belo "
         "dos arcanjos, ele se rebelou contra Deus e foi lançado às "
         "profundezas do Inferno, onde lidera os anjos caídos."),
    # Susano-o nasce de Izanagi (lavagem do rosto após Yomi), não de
    # Izanagi e Izanami. 389 e 999 (variante A, mesmo texto).
    389: ("Um deus violento da lenda japonesa.\n\n"
          "Um dos três deuses nascidos de Izanagi ao lavar o rosto após "
          "retornar de Yomi, e irmão de Amaterasu. Banido de Takamagahara "
          "por comportamento grosseiro, ele depois realizou feitos "
          "heroicos, como matar Orochi e salvar Kushinada, com quem se "
          "casou. Logo depois, ele honra sua irmã com um presente divino, "
          "a espada Kusanagi, que obteve da cauda de Orochi."),
    999: ("Um deus violento da lenda japonesa.\n\n"
          "Um dos três deuses nascidos de Izanagi ao lavar o rosto após "
          "retornar de Yomi, e irmão de Amaterasu. Banido de Takamagahara "
          "por seu comportamento grosseiro, mais tarde ele realizou feitos "
          "heroicos, como matar Orochi e salvar Kushinada, com quem então "
          "se casou. Logo depois, ele homenageia sua irmã com um presente "
          "divino, a espada Kusanagi, que obteve da cauda de Orochi."),
    # Frase genérica idêntica nos três protagonistas de Persona.
    399: ("Protagonista de Persona 5: The Phantom X.\n\n"
          "Estudante do segundo ano da Academia Kokatsu e líder dos "
          "Phantom Thieves sob o codinome Wonder."),
    419: ("Protagonista de Persona 5.\n\n"
          "Líder dos Phantom Thieves of Hearts sob o codinome Joker."),
    429: ("Protagonista de Persona 3.\n\n"
          "Estudante transferido para a Escola Secundária Gekkoukan."),
    # Perfil duplicado do Indra: focar a forma budista.
    549: ("O nome japonês de Sakra, a forma de Indra no budismo.\n\n"
          "Incorporado ao panteão budista como guardião do dharma e rei "
          "dos devas, ele lidera os Quatro Reis Celestiais. Como Indra, "
          "é o deus do trovão da mitologia indiana, que lutou contra "
          "inúmeros inimigos, incluindo Vritra, Asura e Rakshasa."),
    # Hiroko/Beth não são "a" personagem principal (é Aleph).
    1008: ("Heroína principal de Shin Megami Tensei II.\n\n"
           "Cavaleira do Templo do Centro que acompanha Aleph em suas "
           "missões por Tokyo Millennium."),
    1010: ("Segunda heroína de Shin Megami Tensei II.\n\n"
           "Cavaleira do Templo do Centro designada como parceira de "
           "Aleph para ajudá-lo em suas missões."),
    # Desfecho Nuada/Balor é de Nemhain (1030): remover de Macha/A.
    1027: ("Uma das três Deusas da Batalha que aparecem na mitologia "
           "celta, cujo nome vem da palavra para \"planície\".\n\n"
           "Dizem que ela guia os lutadores a uma espiral de fúria e "
           "loucura e depois se banqueteia com as cabeças dos que caem "
           "em batalha. \"Isca para os Frutos da Árvore de Macha\" "
           "refere-se a um costume em que as cabeças dos inimigos eram "
           "usadas para adornar portões como oferenda a ela."),
    1072: ("Uma das três Deusas da Batalha da mitologia celta, cujo nome "
           "vem da palavra para \"planície\".\n\n"
           "Dizem que ela conduz os combatentes a uma espiral de fúria e "
           "loucura e depois se banqueteia com as cabeças dos que caem "
           "em batalha. \"Isca para os Frutos da Árvore de Macha\" "
           "refere-se a um costume em que as cabeças dos inimigos eram "
           "usadas para adornar portões como oferenda a ela."),
    # Parágrafos finais eram texto da Asahi/inventado: trocar pelo
    # fato central documentado (morte e revivência por Dagda).
    1034: ("Protagonista de Shin Megami Tensei IV Apocalypse.\n\n"
           "Cadete caçador de demônios que foi morto e revivido pela "
           "divindade Dagda em troca de servi-lo como seu Godslayer."),
    # Núcleo correto, enfeites não verificados removidos.
    1083: ("Protagonista de Digital Devil Story: Megami Tensei.\n\n"
           "Estudante do ensino médio e gênio da computação, ele criou "
           "o Programa de Invocação de Demônios em busca de vingança "
           "pelo bullying que sofria, e invocou o demônio Loki. "
           "Reencarnação de Izanagi, ele luta ao lado de Yumiko "
           "Shirasagi, a quem protege, contra Loki, Set e o Lorde "
           "Demônio Lúcifer."),
    # Asahi é parceira de Nanashi, não a protagonista; resto é o
    # texto do Dx2 (mantido), com o pronome corrigido.
    1092: ("Parceira de Nanashi em Shin Megami Tensei IV Apocalypse.\n\n"
           "Surgiu do nada quando os desejos de jovens homens e "
           "mulheres que queriam a coragem de enfrentar um futuro já "
           "determinado se uniram.\n\n"
           "Dizem que ela é a personificação de uma pessoa da Tóquio "
           "isolada do ano 203X."),
    1100: ("Antagonista de Shin Megami Tensei if...\n\n"
           "Estudante comum que, após ser ostracizado pelos colegas, "
           "usou o Programa de Invocação de Demônios em busca de poder "
           "e vingança. Como o Imperador Divino, transportou sua "
           "escola para a Expansão e puniu os colegas em masmorras "
           "temáticas dos Sete Pecados Capitais, exceto a Luxúria."),
}

# Grafias: só ortografia/capitalização/hífen com evidência forte na
# wiki ou no pt oficial nativo; comprimento do slot preservado.
NAME_FIXES = {
    143: 'Jack the Ripper',   # grafia de SMT IV em diante (auditoria)
    285: 'Frost Ace',         # grafia canônica (auditoria parte 2)
    293: 'Harihara',          # sem hífen (auditoria parte 2)
    1039: 'Vishnu-Flynn',     # grafia canônica (auditoria parte 5)
    1122: 'Kikuri-Hime A',    # pt oficial nativo 194 = Kikuri-Hime
}

# ---------------- cópia v7 -> v8 e patch ----------------
os.makedirs('build/final-v8/GardenSpeech', exist_ok=True)
for table in TABLES + GARDEN:
    for ext in ('uexp', 'uasset'):
        shutil.copyfile(rel(table, ext, 'build/final-v7'), rel(table, ext))

report = {'base': 'build/final-v7', 'correcoes': {}, 'tabelas': {}}

old_profiles = patch_table('DevilProfile', PROFILE_FIXES)
report['correcoes']['DevilProfile'] = {
    str(i): {'antes': old_profiles[i], 'depois': PROFILE_FIXES[i]}
    for i in sorted(PROFILE_FIXES)}

_, v7_names, _ = parse_entries(rel('CharacterName', 'uexp', 'build/final-v7'))
name_repl = {}
for i, new in NAME_FIXES.items():
    slot = len(v7_names[i]['text'])
    assert len(new) <= slot, (i, new, slot)
    name_repl[i] = new.ljust(slot)
old_names = patch_table('CharacterName', name_repl)
report['correcoes']['CharacterName'] = {
    str(i): {'antes': old_names[i].strip(), 'depois': NAME_FIXES[i]}
    for i in sorted(NAME_FIXES)}
print('DevilProfile:', len(PROFILE_FIXES), 'perfis corrigidos')
print('CharacterName:', len(NAME_FIXES), 'grafias corrigidas')

# Chain Effect: prefixo já traduzido de forma consistente na v7
# ("Efeito em Cadeia:"); garantir que não restou inglês em tabela
# nenhuma da v8.
for table in TABLES + GARDEN:
    _, es, _ = parse_entries(rel(table, 'uexp'), validate_size=table not in GARDEN)
    assert not [i for i, e in enumerate(es) if 'Chain Effect' in e['text']], table
_, prof8, _ = parse_entries(rel('DevilProfile', 'uexp'))
n_chain = sum('Efeito em Cadeia:' in e['text'] for e in prof8)
report['chain_effect'] = {'prefixo_pt': 'Efeito em Cadeia:',
                          'perfis_com_prefixo': n_chain,
                          'restante_em_ingles': 0}
print('Chain Effect: prefixo pt em', n_chain, 'perfis; inglês restante: 0')

# sem perfil / "???": intactos, sem inventar lore
_, names8, _ = parse_entries(rel('CharacterName', 'uexp'))
sem_perfil = [783, 942, 963, 1011, 1120, 1134, 1197]
for i in sem_perfil:
    assert not real(prof8[i]['text']), i
for i in (177, 985):
    assert prof8[i]['text'].strip() == '???', i
assert 'Parvati' in prof8[1089]['text']  # Sheeva: criação do mod, intacta
report['sem_correcao'] = {
    'sem_perfil': {str(i): names8[i]['text'].strip() for i in sem_perfil},
    'interrogacao': {str(i): names8[i]['text'].strip() for i in (177, 985)},
    'sheeva_1089': 'sem canon na wiki; perfil do mod mantido',
}
print('sem perfil/???/Sheeva: intactos')

# ---------------- Validações completas (padrão v7) ----------------
CHECKS = [
    ('CharacterName', 'mod-en/CharacterName.uexp', 'oficial-pt/CharacterName.uexp'),
    ('DevilRace', 'mod-en/DevilRace.uexp', 'oficial-pt/DevilRace.uexp'),
    ('ItemName', 'mod-en/ItemName.uexp', 'oficial-pt/ItemName.uexp'),
    ('ItemHelpMess', 'mod-en/ItemHelpMess.uexp', 'oficial-pt/ItemHelpMess.uexp'),
    ('DevilProfile', 'mod-en/DevilProfile.uexp', 'oficial-pt/DevilProfile.uexp'),
    ('SkillName', 'mod-en/SkillName.uexp', 'oficial-pt/SkillName.uexp'),
    ('SkillHelpMess', 'mod-en/SkillHelpMess.uexp', 'oficial-pt/SkillHelpMess.uexp'),
    ('LoadingMess', 'mod-en/LoadingMess.uexp', 'oficial-pt/LoadingMess.uexp'),
] + [(g, f'mod-en/GardenSpeech/{g}.uexp', f'oficial-pt/GardenSpeech/{g}.uexp')
     for g in GARDEN]

for table, mod_path, pt_path in CHECKS:
    is_garden = table in GARDEN
    raw = open(rel(table, 'uexp'), 'rb').read()
    _, v8, _ = parse_entries(rel(table, 'uexp'), validate_size=not is_garden)
    _, v7, _ = parse_entries(rel(table, 'uexp', 'build/final-v7'),
                             validate_size=not is_garden)
    _, mod_e, _ = parse_entries(mod_path, validate_size=not is_garden)
    pt_raw, pt_e, _ = parse_entries(pt_path, validate_size=not is_garden)
    if is_garden:
        assert struct.unpack_from('<i', v8[0]['prefix'],
                                  len(v8[0]['prefix']) - 31)[0] == 55 + v8[0]['payload'], table
    assert struct.unpack_from('<q', raw, 16)[0] == len(raw) - 49, table
    assert struct.unpack_from('<q', raw, 53)[0] == len(raw) - 102, table
    expected_count = struct.unpack_from('<i', pt_raw, 33)[0] if is_garden else len(v8)
    assert struct.unpack_from('<i', raw, 33)[0] == expected_count, table
    assert len(v8) == (len(pt_e) if is_garden else max(len(mod_e), len(pt_e))), table
    # diff vs v7: só os índices corrigidos, nas 2 tabelas corrigidas
    # entrada 0: prefixo contém o cabeçalho (offsets 16/53 mudam com
    # o tamanho do arquivo); comparar só a partir de 102 nela
    diffs = [i for i in range(len(v8))
             if v8[i]['textfield'] != v7[i]['textfield']
             or v8[i]['hashfield'] != v7[i]['hashfield']
             or v8[i]['prefix'][102 if i == 0 else 0:]
                != v7[i]['prefix'][102 if i == 0 else 0:]]
    expected = {'DevilProfile': set(PROFILE_FIXES),
                'CharacterName': set(NAME_FIXES)}.get(table, set())
    assert set(diffs) == expected, (table, diffs[:10])
    # zero buraco onde o mod tem texto real (sem perfil do mod não conta)
    lim = min(len(mod_e), len(v8))
    buracos = [i for i in range(lim)
               if real(mod_e[i]['text']) and not real(v8[i]['text'])]
    if table == 'GardenSpeechMsg_008_Girl':
        buracos = [i for i in buracos if i != 80]
    assert not buracos, (table, buracos[:10])
    # nativos pt byte a byte; DevilProfile/SkillName seguem a
    # validação da v6/v7 (diff vs v5 só nos índices traduzidos),
    # porque perfis nativos com Chain Effect já foram sobrescritos
    # nas versões anteriores validadas em jogo
    if table in ('DevilProfile', 'SkillName'):
        _, base_e, _ = parse_entries(f'build/final-v5/{table}.uexp')
        diffs5 = [i for i in range(len(base_e))
                  if v8[i]['textfield'] != base_e[i]['textfield']
                  or v8[i]['hashfield'] != base_e[i]['hashfield']]
        if table == 'DevilProfile':
            expected5 = set(PROFILE_FIXES)
            for n in range(1, 7):
                expected5 |= {int(i) for i in
                              json.load(open(f'traducoes/v6/perfis-lote{n}.json'))[table]}
        else:
            expected5 = {int(i) for i in
                         json.load(open('traducoes/v6/skillname.json'))[table]}
        assert set(diffs5) <= expected5, (table, diffs5[:10])
    else:
        nat_diff = [i for i in range(len(pt_e)) if real(pt_e[i]['text'])
                    and (v8[i]['textfield'] != pt_e[i]['textfield']
                         or v8[i]['hashfield'] != pt_e[i]['hashfield'])]
        assert not nat_diff, (table, nat_diff[:10])
    # SerialSize no uasset
    u = open(rel(table, 'uasset'), 'rb').read()
    assert struct.pack('<q', len(raw) - 4) in u, table
    # tags preservadas nos índices do buraco mod-only
    hole_idx = [i for i in range(min(len(mod_e), len(v8)))
                if real(mod_e[i]['text'])
                and (i >= len(pt_e) or not real(pt_e[i]['text']))]
    for i in hole_idx:
        assert re.findall(r'<[^>]+>', mod_e[i]['text']) == \
            re.findall(r'<[^>]+>', v8[i]['text']), (table, i)
    # todo FName dentro do name map do .uasset pt
    names = name_map(rel(table, 'uasset'))
    fnames = TagParser(raw, names).run()
    bad = [(pos, idx, num, kind) for pos, idx, num, kind in fnames
           if not 0 <= idx < len(names)]
    assert not bad, (table, bad[:10])
    report['tabelas'][table] = {
        'pak_path': PAK_PREFIX + PAK[table] + '.uexp/.uasset',
        'entries': len(v8), 'size_uexp': len(raw),
        'name_map': len(names), 'fnames': len(fnames),
        'fname_max_idx': max(idx for _, idx, _, _ in fnames),
        'fnames_fora_do_mapa': 0, 'buracos': 0, 'validado': True,
    }
    print(table, 'validado:', len(v8), 'entradas,', len(fnames),
          'FNames dentro do mapa de', len(names), ', buracos 0')

# diff v8 vs v7: só DevilProfile (uexp+uasset, tamanho mudou) e
# CharacterName.uexp (slot preservado, uasset idêntico)
changed = []
for table in TABLES + GARDEN:
    for ext in ('uexp', 'uasset'):
        a = open(rel(table, ext, 'build/final-v7'), 'rb').read()
        b = open(rel(table, ext), 'rb').read()
        if a != b:
            changed.append(f'{table}.{ext}')
assert sorted(changed) == ['CharacterName.uexp', 'DevilProfile.uasset',
                           'DevilProfile.uexp'], changed
report['diff_vs_v7'] = changed
print('diff vs v7:', changed)

_, item8, _ = parse_entries(rel('ItemName', 'uexp'))
assert item8[416]['text'].rstrip() == 'Essência de Albion'

report['arquivos'] = {}
for root, _, files in os.walk('build/final-v8'):
    for f in sorted(files):
        if f == 'build-info-v8.json':
            continue
        p = os.path.join(root, f)
        relp = os.path.relpath(p, 'build/final-v8')
        report['arquivos'][relp] = {
            'size': os.path.getsize(p),
            'md5': hashlib.md5(open(p, 'rb').read()).hexdigest()}
        print(relp, report['arquivos'][relp]['size'],
              report['arquivos'][relp]['md5'])

json.dump(report, open('build/final-v8/build-info-v8.json', 'w'),
          ensure_ascii=False, indent=1)
json.dump(report['correcoes'], open('traducoes/correcoes-v8.json', 'w'),
          ensure_ascii=False, indent=1)
print('build/final-v8 pronta e validada')
