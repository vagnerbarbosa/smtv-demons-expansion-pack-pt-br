#!/usr/bin/env python3
"""Gera build/final-v7: corrige o crash da v6 (confirmado em jogo 2026-12-27:
sem SkillHelpMess o jogo abriu e carregou o save).

Causa: as 1.050 entradas anexadas da SkillHelpMess vieram com prefixo do
mod en, cujos índices FName apontam para o name map do .uasset en do mod
(2024-2028, 1288, labels 34-1283), mas o pak filho usa o .uasset pt
oficial, cujo name map tem 979 nomes (0-978). Índice fora do mapa na
carga da tabela = crash ao abrir. Mesmo mecanismo, menor, na DevilRace:
labels das 4 raças anexadas (79/80/82/83) num name map pt de 79 nomes
(0-78) — não crashou na abertura, mas é inválido quando a tabela é lida.

Correção (patch in-place, mesmo tamanho, textos/hashes intactos):
- SkillHelpMess, entradas anexadas 950-1999 + tail:
  * FName de propriedade/tipo/struct/inner: -1050
    (2024->974 SoftObjectProperty, 2025->975 StrProperty,
     2026->976 StructProperty, 2027->977 TextProperty,
     2028->978 Voice, 1288->238 ScriptMessagePageData,
     1287->237 ScriptMessageIconData);
  * MessageLabel: nome genérico existente no mapa pt
    (18 = NotUsed_SKILL_ID_002_HELP; o mapa pt não tem um genérico
    SKILL_ID puro) com Number = índice+1, único por entrada.
- DevilRace, raças anexadas 50-53:
  * MessageLabel -> 66 = NotUsed_GROUP_ID_DUMMY, Number = índice+1.
- Demais 19 tabelas: cópia byte a byte da v6 (variante b já validada
  em jogo). .uasset todos inalterados (tamanho não muda).

Validação nova (além das da v6): parser de FPropertyTags consome cada
.uexp inteira e todo FName (tag name/type, struct name, inner type,
NameProperty value, SoftObject path) está dentro do name map do
.uasset pt correspondente, nas 21 tabelas.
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

def rel(table, ext, version='build/final-v7'):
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

def name_map(uasset_path):
    """Name map do .uasset (package summary: TotalHeaderSize, FolderName
    FString, PackageFlags, NameCount, NameOffset; nomes = FString + 4
    bytes de hash)."""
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
    """Parser de FPropertyTags da .uexp inteira. Coleta todo FName com
    posição/kind; falha se a stream não consumir exatamente o arquivo
    (menos os 8 bytes finais: int32 0 + tag do package)."""
    def __init__(self, data, names, aliases=None):
        # aliases: índice fora do mapa -> nome, para parsear a v6
        # quebrada (tipos 2024-2028 do mapa en) antes do remapeamento
        self.d, self.names, self.fnames = data, names, []
        self.aliases = aliases or {}

    def fname(self, pos, kind):
        idx, num = struct.unpack_from('<ii', self.d, pos)
        self.fnames.append((pos, idx, num, kind))
        return idx, num

    def name_str(self, idx):
        if idx in self.aliases:
            return self.aliases[idx]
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
            self.fnames.pop()  # tag_header relê o nome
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

# ---------------- cópia v6 -> v7 ----------------
os.makedirs('build/final-v7/GardenSpeech', exist_ok=True)
for table in TABLES + GARDEN:
    for ext in ('uexp', 'uasset'):
        shutil.copyfile(rel(table, ext, 'build/final-v6'), rel(table, ext))

report = {'base': 'build/final-v6', 'correcoes': {}, 'tabelas': {}}

# ---------------- SkillHelpMess: remapear anexadas + tail ----------------
table = 'SkillHelpMess'
names = name_map(rel(table, 'uasset'))
assert len(names) == 979 and names[18] == 'NotUsed_SKILL_ID_002_HELP'
_, entries, _ = parse_entries(rel(table, 'uexp'))
assert len(entries) == 2000
appended_start = entries[950]['prefix_start']
# posição -> índice da entrada (prefixo de cada anexada; tail fica sem)
entry_of_pos = {}
for i in range(950, 2000):
    start = entries[i]['prefix_start']
    for pos in range(start, start + len(entries[i]['prefix'])):
        entry_of_pos[pos] = i

REMAP = {2024: 974, 2025: 975, 2026: 976, 2027: 977, 2028: 978, 1288: 238, 1287: 237}
EXPECTED = {974: 'SoftObjectProperty', 975: 'StrProperty',
            976: 'StructProperty', 977: 'TextProperty', 978: 'Voice',
            238: 'ScriptMessagePageData',
            237: 'ScriptMessageIconData'}
for new_idx, expected in EXPECTED.items():
    assert names[new_idx] == expected, (new_idx, names[new_idx])
data = bytearray(open(rel(table, 'uexp'), 'rb').read())
aliases = {old: EXPECTED[new] for old, new in REMAP.items()}
fnames = TagParser(bytes(data), names, aliases).run()
patched = {'propriedade': 0, 'label': 0, 'tail_propriedade': 0}
for pos, idx, num, kind in fnames:
    if pos < appended_start:
        assert 0 <= idx < len(names), (pos, idx, kind)
        continue
    if kind == 'name_value':
        i = entry_of_pos[pos]
        struct.pack_into('<ii', data, pos, 18, i + 1)
        patched['label'] += 1
    elif idx in REMAP:
        struct.pack_into('<i', data, pos, REMAP[idx])
        patched['tail_propriedade' if pos not in entry_of_pos
                else 'propriedade'] += 1
    else:
        # FName da cabeça do mapa, idêntico pt/mod (MessageID etc.)
        assert 0 <= idx < len(names), (pos, idx, kind)
assert patched['label'] == 1050, patched
open(rel(table, 'uexp'), 'wb').write(bytes(data))
report['correcoes'][table] = {
    'anexadas': '950-1999 + tail',
    'remap_propriedade': {str(k): v for k, v in REMAP.items()},
    'label': '18 (NotUsed_SKILL_ID_002_HELP), Number=indice+1',
    'fnames_corrigidos': patched,
}
print(table, 'corrigida:', patched)

# prefixos anexados == template pt (entrada 1) exceto MessageID/label/Size
_, pt_entries, pt_tail = parse_entries('oficial-pt/SkillHelpMess.uexp')
_, v7_entries, v7_tail = parse_entries(rel(table, 'uexp'))
template = pt_entries[1]['prefix']
for i in range(950, 2000):
    p = v7_entries[i]['prefix']
    diffs = [o for o in range(len(p)) if p[o] != template[o]]
    assert set(diffs) <= {345, 346, 374, 375, 376, 377, 378, 379, 398, 399}, (i, diffs)
    assert struct.unpack_from('<i', p, 345)[0] == i
    assert struct.unpack_from('<ii', p, 374) == (18, i + 1)
assert v7_tail == pt_tail, 'tail v7 difere do tail pt oficial'
print(table, 'prefixos anexados = template pt (exceto ID/label/Size); tail = pt')

# ---------------- DevilRace: label das 4 anexadas ----------------
table = 'DevilRace'
names = name_map(rel(table, 'uasset'))
assert len(names) == 79 and names[66] == 'NotUsed_GROUP_ID_DUMMY'
_, entries, _ = parse_entries(rel(table, 'uexp'))
assert len(entries) == 54
data = bytearray(open(rel(table, 'uexp'), 'rb').read())
fnames = TagParser(bytes(data), names).run()
bad = [(pos, idx, num, kind) for pos, idx, num, kind in fnames
       if not 0 <= idx < len(names)]
assert len(bad) == 4 and all(k == 'name_value' for *_, k in bad), bad
label_pos = {entries[i]['prefix_start'] + 374: i for i in range(50, 54)}
assert set(label_pos) == {pos for pos, *_ in bad}, (label_pos, bad)
for pos, idx, num, kind in bad:
    struct.pack_into('<ii', data, pos, 66, label_pos[pos] + 1)
open(rel(table, 'uexp'), 'wb').write(bytes(data))
report['correcoes'][table] = {
    'anexadas': '50-53',
    'label': '66 (NotUsed_GROUP_ID_DUMMY), Number=indice+1',
    'fnames_corrigidos': {'label': 4},
    'labels_originais_fora_do_mapa': [idx for _, idx, _, _ in bad],
}
print(table, 'corrigida: 4 labels -> NotUsed_GROUP_ID_DUMMY_Number')

# ---------------- Validações (v6 + FName em todas) ----------------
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
    _, v7, _ = parse_entries(rel(table, 'uexp'), validate_size=not is_garden)
    _, v6, _ = parse_entries(rel(table, 'uexp', 'build/final-v6'),
                             validate_size=not is_garden)
    _, mod_e, _ = parse_entries(mod_path, validate_size=not is_garden)
    pt_raw, pt_e, _ = parse_entries(pt_path, validate_size=not is_garden)
    if is_garden:
        assert struct.unpack_from('<i', v7[0]['prefix'],
                                  len(v7[0]['prefix']) - 31)[0] == 55 + v7[0]['payload'], table
    assert struct.unpack_from('<q', raw, 16)[0] == len(raw) - 49, table
    assert struct.unpack_from('<q', raw, 53)[0] == len(raw) - 102, table
    expected_count = struct.unpack_from('<i', pt_raw, 33)[0] if is_garden else len(v7)
    assert struct.unpack_from('<i', raw, 33)[0] == expected_count, table
    assert len(v7) == (len(pt_e) if is_garden else max(len(mod_e), len(pt_e))), table
    # textos e hashes idênticos à v6 (correção é só FName)
    assert [e['textfield'] for e in v7] == [e['textfield'] for e in v6], table
    assert [e['hashfield'] for e in v7] == [e['hashfield'] for e in v6], table
    # zero buraco onde o mod tem texto real
    lim = min(len(mod_e), len(v7))
    buracos = [i for i in range(lim)
               if real(mod_e[i]['text']) and not real(v7[i]['text'])]
    if table == 'GardenSpeechMsg_008_Girl':
        buracos = [i for i in buracos if i != 80]
    assert not buracos, (table, buracos[:10])
    # nativos pt byte a byte (DevilProfile/SkillName: diff só vs v5
    # nos índices traduzidos, como na validação da v6)
    if table in ('DevilProfile', 'SkillName'):
        _, base_e, _ = parse_entries(f'build/final-v5/{table}.uexp')
        diffs = [i for i in range(len(base_e))
                 if v7[i]['textfield'] != base_e[i]['textfield']
                 or v7[i]['hashfield'] != base_e[i]['hashfield']]
        if table == 'DevilProfile':
            expected = set()
            for n in range(1, 7):
                expected |= {int(i) for i in
                             json.load(open(f'traducoes/v6/perfis-lote{n}.json'))[table]}
        else:
            expected = {int(i) for i in
                        json.load(open('traducoes/v6/skillname.json'))[table]}
        assert set(diffs) <= expected, (table, diffs[:10])
    else:
        nat_diff = [i for i in range(len(pt_e)) if real(pt_e[i]['text'])
                    and (v7[i]['textfield'] != pt_e[i]['textfield']
                         or v7[i]['hashfield'] != pt_e[i]['hashfield'])]
        assert not nat_diff, (table, nat_diff[:10])
    # SerialSize no uasset
    u = open(rel(table, 'uasset'), 'rb').read()
    assert struct.pack('<q', len(raw) - 4) in u, table
    # tags preservadas nos índices do buraco mod-only
    hole_idx = [i for i in range(min(len(mod_e), len(v7)))
                if real(mod_e[i]['text'])
                and (i >= len(pt_e) or not real(pt_e[i]['text']))]
    for i in hole_idx:
        assert re.findall(r'<[^>]+>', mod_e[i]['text']) == \
            re.findall(r'<[^>]+>', v7[i]['text']), (table, i)
    # NOVA: todo FName dentro do name map do .uasset pt
    names = name_map(rel(table, 'uasset'))
    fnames = TagParser(raw, names).run()
    bad = [(pos, idx, num, kind) for pos, idx, num, kind in fnames
           if not 0 <= idx < len(names)]
    assert not bad, (table, bad[:10])
    report['tabelas'][table] = {
        'pak_path': PAK_PREFIX + PAK[table] + '.uexp/.uasset',
        'entries': len(v7), 'size_uexp': len(raw),
        'name_map': len(names), 'fnames': len(fnames),
        'fname_max_idx': max(idx for _, idx, _, _ in fnames),
        'fnames_fora_do_mapa': 0, 'buracos': 0, 'validado': True,
    }
    print(table, 'validado:', len(v7), 'entradas,', len(fnames),
          'FNames dentro do mapa de', len(names), ', buracos 0')

# diff v7 vs v6: só SkillHelpMess e DevilRace .uexp
changed = []
for table in TABLES + GARDEN:
    for ext in ('uexp', 'uasset'):
        a = open(rel(table, ext, 'build/final-v6'), 'rb').read()
        b = open(rel(table, ext), 'rb').read()
        if a != b:
            assert len(a) == len(b), table
            changed.append((f'{table}.{ext}',
                            sum(1 for x, y in zip(a, b) if x != y)))
assert [c[0] for c in changed] == ['DevilRace.uexp', 'SkillHelpMess.uexp'], changed
report['diff_vs_v6'] = {name: {'bytes_diferentes': n} for name, n in changed}
print('diff vs v6:', changed)

_, item7, _ = parse_entries(rel('ItemName', 'uexp'))
assert item7[416]['text'].rstrip() == 'Essência de Albion'
print('ItemName 416 =', item7[416]['text'].rstrip())

report['arquivos'] = {}
for root, _, files in os.walk('build/final-v7'):
    for f in sorted(files):
        if f == 'build-info-v7.json':
            continue
        p = os.path.join(root, f)
        relp = os.path.relpath(p, 'build/final-v7')
        report['arquivos'][relp] = {
            'size': os.path.getsize(p),
            'md5': hashlib.md5(open(p, 'rb').read()).hexdigest()}
        print(relp, report['arquivos'][relp]['size'],
              report['arquivos'][relp]['md5'])

json.dump(report, open('build/final-v7/build-info-v7.json', 'w'),
          ensure_ascii=False, indent=1)
print('build/final-v7 pronta e validada')
