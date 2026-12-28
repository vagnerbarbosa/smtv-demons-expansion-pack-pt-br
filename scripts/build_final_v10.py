"""Gera build/final-v10/ (Sp014, 21 tabelas) e build/final-antiga-v3/ (versão
antiga, 20 tabelas) apertando a quebra de linha dos perfis do
compêndio. A v9 (limite 40 caracteres, requebra em 34) foi validada
em jogo em 2026-12-27: 99% certo, mas alguns perfis
ainda escapavam pouca coisa da caixa (fotos: Remiel, primeira linha
"Um dos sete arcanjos que servem a Deus." com 39 caracteres
encostando/escapando; Koppa Tengu com linhas longas escapando à
direita).

Calibração v10 (fonte proporcional: contar caracteres não basta):
larguras medidas com as métricas da Noto Sans (advance por
caractere, em em; tabela embutida abaixo), aproximação da fonte
do jogo:
- Remiel, linha que escapa: 39 caracteres, 19,59 em.
- Koppa Tengu, linha que escapa: 37 caracteres, 18,59 em
  (perfil nativo do pt oficial: até o oficial escapa às vezes;
  a maior largura oficial é 19,03 em, 99% das linhas <= 18,04 em,
  mediana 15,19 em).
- Linhas de 34 caracteres do oficial cabem, mas uma linha de
  34 caracteres largos chega a 19,12 em nos nossos perfis: o
  teto de caracteres sozinho não protege.
Regra adotada, só nos perfis TRADUZIDOS (texto diferente do pt
oficial; nativos ficam byte a byte como a Atlus fez): requebrar
cada parágrafo inteiro (linhas unidas, quebras refeitas) com
largura máxima de 17,6 em E no máximo 34 caracteres por linha —
margem de ~5% abaixo da menor largura que escapou nas fotos
(18,59 em) e abaixo do p99 oficial (18,04 em). Cabeçalhos de
"Efeito em Cadeia:" (duas primeiras linhas terminadas em ":")
e os parágrafos (\\n\\n) são preservados. Sem mudar o texto além
de quebras e espaços junto a elas.

Outras tabelas: sem correção, como na v9 (SkillHelpMess/
ItemHelpMess a UI quebra sozinha; LoadingMess/GardenSpeech
dentro do máximo oficial).

Mecânica: comprimento livre com Size em offset_hash-31 =
55+payload, cabeçalho offsets 16/53 e SerialSize recalculados
(técnica validada em jogo desde a v3).
"""
import hashlib, json, os, re, shutil, struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
PH = re.compile(r'^(NOT ?USED|.*_ID_\d+.*|.*_NAME_\d+$|DUMMY)', re.I)
real = lambda t: bool(t.strip()) and not PH.match(t.strip())
TAG = re.compile(r'<[^>]*>')

LARGURA_MAX_EM = 17.6  # teto de largura (Noto Sans, em)
MAX_CARACTERES = 34    # teto de caracteres por linha
# Advance por caractere da Noto Sans (em), medido com PIL
# ImageFont.getlength a 1000pt / 1000 para todo caractere que
# aparece nos perfis das duas builds.
LARGURAS = {" ": 0.26, "!": 0.269, "\"": 0.408, "%": 0.831, "'": 0.225, "(": 0.3, ")": 0.3, "+": 0.572, ",": 0.268, "-": 0.322, ".": 0.268, "/": 0.372, "0": 0.572, "1": 0.572, "2": 0.572, "3": 0.572, "4": 0.572, "5": 0.572, "6": 0.572, "7": 0.572, "8": 0.572, "9": 0.572, ":": 0.268, ";": 0.268, "?": 0.434, "A": 0.639, "B": 0.65, "C": 0.632, "D": 0.73, "E": 0.556, "F": 0.519, "G": 0.728, "H": 0.741, "I": 0.339, "J": 0.273, "K": 0.619, "L": 0.524, "M": 0.907, "N": 0.76, "O": 0.781, "P": 0.605, "Q": 0.781, "R": 0.622, "S": 0.549, "T": 0.556, "U": 0.731, "V": 0.6, "W": 0.93, "X": 0.586, "Y": 0.566, "Z": 0.572, "_": 0.444, "a": 0.561, "b": 0.615, "c": 0.48, "d": 0.615, "e": 0.564, "f": 0.344, "g": 0.615, "h": 0.618, "i": 0.258, "j": 0.258, "k": 0.534, "l": 0.258, "m": 0.935, "n": 0.618, "o": 0.605, "p": 0.615, "q": 0.615, "r": 0.413, "s": 0.479, "t": 0.361, "u": 0.618, "v": 0.508, "w": 0.786, "x": 0.529, "y": 0.51, "z": 0.47, "º": 0.376, "À": 0.639, "Á": 0.639, "É": 0.556, "Í": 0.339, "Ó": 0.781, "Ú": 0.731, "à": 0.561, "á": 0.561, "â": 0.561, "ã": 0.561, "æ": 0.864, "ç": 0.48, "è": 0.564, "é": 0.564, "ê": 0.564, "í": 0.258, "ð": 0.605, "ó": 0.605, "ô": 0.605, "õ": 0.605, "ö": 0.605, "ù": 0.618, "ú": 0.618, "ō": 0.605, "š": 0.479, "ṣ": 0.479, "–": 0.5, "—": 1.0, "“": 0.359, "”": 0.359}
largura = lambda s: sum(LARGURAS.get(c, 0.6) for c in s)

GARDEN = ['GardenSpeechMsg_001_Boy', 'GardenSpeechMsg_002_Young',
          'GardenSpeechMsg_003_Hero', 'GardenSpeechMsg_005_Gentle',
          'GardenSpeechMsg_006_Ijin', 'GardenSpeechMsg_007_Oldman',
          'GardenSpeechMsg_008_Girl', 'GardenSpeechMsg_009_Gal',
          'GardenSpeechMsg_010_Lady', 'GardenSpeechMsg_011_Witch',
          'GardenSpeechMsg_012_Beast', 'GardenSpeechMsg_013_Heeho',
          'GardenSpeechMsg_014_Kaijin']

BUILDS = [
    {'src': 'build/final-v9', 'dst': 'build/final-v10',
     'tables': ['CharacterName', 'DevilRace', 'LoadingMess',
                'DevilProfile', 'SkillName', 'SkillHelpMess',
                'ItemName', 'ItemHelpMess'],
     'info': 'build-info-v10.json'},
    {'src': 'build/final-antiga-v2', 'dst': 'build/final-antiga-v3',
     'tables': ['CharacterName', 'DevilRace', 'LoadingMess',
                'DevilProfile', 'SkillName', 'SkillHelpMess',
                'ItemName'],
     'info': 'build-info-antiga-v3.json'},
]

def rel(build_dir, table, ext):
    sub = 'GardenSpeech/' if table in GARDEN else ''
    return f'{build_dir}/{sub}{table}.{ext}'

def parse_entries(path, validate_size=True):
    d = open(path, 'rb').read()
    entries, prev_end = [], 0
    for m in PAT.finditer(d):
        lf = struct.unpack_from('<i', d, m.end())[0]
        payload = abs(lf) * (2 if lf < 0 else 1)
        text_end = m.end() + 4 + payload
        raw = d[m.end() + 4:text_end - (2 if lf < 0 else 1)]
        entries.append({
            'prefix': d[prev_end:m.start()],
            'hashfield': d[m.start():m.end()],
            'hash': m.group(1).decode(),
            'lf': lf, 'payload': payload,
            'text': raw.decode('utf-16-le' if lf < 0 else 'ascii'),
            'textfield': d[m.end():text_end],
        })
        prev_end = text_end
    tail = d[prev_end:]
    if validate_size:
        for e in entries:
            assert struct.unpack_from(
                '<i', e['prefix'], len(e['prefix']) - 31)[0] \
                == 55 + e['payload'], path
    return d, entries, tail

def encode_text(text):
    try:
        raw = text.encode('ascii')
        return struct.pack('<i', len(raw) + 1) + raw + b'\x00'
    except UnicodeEncodeError:
        raw = text.encode('utf-16-le')
        return struct.pack('<i', -(len(text) + 1)) + raw + b'\x00\x00'

def patch_table(build_dir, table, replacements):
    _, entries, tail = parse_entries(rel(build_dir, table, 'uexp'))
    old, out = {}, bytearray()
    for i, e in enumerate(entries):
        prefix = bytearray(e['prefix'])
        if i in replacements:
            old[i] = e['text']
            textfield = encode_text(replacements[i])
            struct.pack_into('<i', prefix, len(prefix) - 31,
                             55 + len(textfield) - 4)
        else:
            textfield = e['textfield']
        out += prefix + e['hashfield'] + textfield
    out += tail
    struct.pack_into('<q', out, 16, len(out) - 49)
    struct.pack_into('<q', out, 53, len(out) - 102)
    old_size = os.path.getsize(rel(build_dir, table, 'uexp'))
    open(rel(build_dir, table, 'uexp'), 'wb').write(bytes(out))
    u = bytearray(open(rel(build_dir, table, 'uasset'), 'rb').read())
    needle = struct.pack('<q', old_size - 4)
    assert u.count(needle) == 1, table
    struct.pack_into('<q', u, u.find(needle), len(out) - 4)
    open(rel(build_dir, table, 'uasset'), 'wb').write(bytes(u))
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
    """Idêntico ao da v7/v8: consome a .uexp e coleta todo FName."""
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
        return {'name': self.name_str(nidx), 'type': tname,
                'size': size, 'arr': arr, 'extra': extra}, p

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

def requebrar(text):
    """Requebra cada parágrafo por largura proporcional.

    Linhas consecutivas de um parágrafo são unidas e as quebras
    refeitas (greedy) respeitando LARGURA_MAX_EM e
    MAX_CARACTERES. Linhas vazias (parágrafos) e os cabeçalhos
    de "Efeito em Cadeia:" (duas primeiras linhas terminadas em
    ":") ficam como estão.
    """
    out, buf = [], []
    def flush():
        if not buf:
            return
        cur = ''
        for word in ' '.join(buf).split():
            cand = (cur + ' ' + word).strip()
            if cur and (largura(cand) > LARGURA_MAX_EM
                        or len(cand) > MAX_CARACTERES):
                out.append(cur)
                cur = word
            else:
                cur = cand
        if cur:
            out.append(cur)
        buf.clear()
    for j, line in enumerate(text.split('\n')):
        if not line.strip():
            flush()
            out.append('')
        elif j < 2 and line.rstrip().endswith(':'):
            flush()
            out.append(line.rstrip())
        else:
            buf.append(line.strip())
    flush()
    return '\n'.join(out)

def max_line(texts, strip_tags=False):
    best = 0
    for t in texts:
        if not real(t):
            continue
        for line in t.split('\n'):
            if strip_tags:
                line = TAG.sub('', line)
            best = max(best, len(line))
    return best

# ---------------- regra: evidência nas fontes ----------------
_, pt_prof, _ = parse_entries('oficial-pt/DevilProfile.uexp')
pt_texts = [e['text'] for e in pt_prof if real(e['text'])]
assert all('\n' in t for t in pt_texts)
pt_larguras = sorted(largura(l) for t in pt_texts
                     for l in t.split('\n') if l.strip())
print(f'DevilProfile pt oficial: {len(pt_texts)} perfis, linha '
      f'máxima {max_line(pt_texts)} caracteres / '
      f'{pt_larguras[-1]:.2f} em, p99 '
      f'{pt_larguras[int(0.99 * len(pt_larguras))]:.2f} em')
# calibração das fotos de 2026-12-27 (v9 em jogo)
assert largura('Um dos sete arcanjos que servem a Deus.') > 19.5
assert largura('membro da raça tengu. Acredita-se que') > 18.5
assert LARGURA_MAX_EM < 18.04  # abaixo do p99 oficial

for build in BUILDS:
    src, dst, tables = build['src'], build['dst'], build['tables']
    if not os.path.isdir(src):
        print(f'{dst}: pulado (sem {src}/)')
        continue
    os.makedirs(f'{dst}/GardenSpeech', exist_ok=True)
    for table in tables + GARDEN:
        for ext in ('uexp', 'uasset'):
            shutil.copyfile(rel(src, table, ext), rel(dst, table, ext))

    # ---- varredura DevilProfile ----
    # traduzidos = texto diferente do pt oficial; nativos intactos
    _, entries, _ = parse_entries(rel(dst, 'DevilProfile', 'uexp'))
    traduzidos = [i for i, e in enumerate(entries)
                  if real(e['text'])
                  and e['text'] != pt_prof[i]['text']]
    repl, antes_max, antes_larg = {}, {}, {}
    for i in traduzidos:
        antes_max[i] = max(len(l)
                           for l in entries[i]['text'].split('\n'))
        antes_larg[i] = max(largura(l)
                            for l in entries[i]['text'].split('\n'))
        novo = requebrar(entries[i]['text'])
        if novo != entries[i]['text']:
            repl[i] = novo
    old = patch_table(dst, 'DevilProfile', repl)
    print(f'{dst}: {len(traduzidos)} perfis traduzidos, '
          f'{len(repl)} requebrados (maior linha antes: '
          f'{max(antes_max.values())} caracteres / '
          f'{max(antes_larg.values()):.2f} em)')

    # ---- outras tabelas: mesmo padrão? ----
    outras = {}
    for table in tables + GARDEN:
        if table == 'DevilProfile':
            continue
        _, es, _ = parse_entries(rel(dst, table, 'uexp'),
                                 validate_size=table not in GARDEN)
        texts = [e['text'] for e in es]
        outras[table] = {
            'max_line': max_line(texts, strip_tags=table in GARDEN),
            'com_quebra': sum('\n' in t for t in texts if real(t)),
            'reais': sum(real(t) for t in texts),
        }
    # SkillHelpMess/ItemHelpMess: sem \n em fonte nenhuma (UI quebra
    # sozinha); LoadingMess/GardenSpeech dentro do máximo oficial.
    assert outras['SkillHelpMess']['com_quebra'] == 0
    if 'ItemHelpMess' in outras:
        assert outras['ItemHelpMess']['com_quebra'] == 0
    assert outras['LoadingMess']['max_line'] <= 62
    assert all(outras[g]['max_line'] <= 67 for g in GARDEN)

    # ---- validações completas ----
    report = {
        'base': src,
        'regra': {
            'largura_max_em': LARGURA_MAX_EM,
            'max_caracteres': MAX_CARACTERES,
            'evidencia': 'v9 em jogo (2026-12-27): Remiel 39 '
                         'caracteres/19,59 em e Koppa Tengu 37/'
                         '18,59 em escapam da caixa; pt oficial '
                         'p99 18,04 em, máximo 19,03 em; teto '
                         'adotado 17,6 em e 34 caracteres, só '
                         'nos perfis traduzidos',
        },
        'perfis_traduzidos': len(traduzidos),
        'perfis_corrigidos': len(repl),
        'indices_corrigidos': sorted(repl),
        'maior_linha_antes': max(antes_max.values()),
        'maior_largura_antes_em': round(max(antes_larg.values()), 2),
        'outras_tabelas_sem_correcao': outras,
        'tabelas': {},
    }
    for table in tables + GARDEN:
        is_garden = table in GARDEN
        raw = open(rel(dst, table, 'uexp'), 'rb').read()
        _, new_e, _ = parse_entries(rel(dst, table, 'uexp'),
                                    validate_size=not is_garden)
        _, old_e, _ = parse_entries(rel(src, table, 'uexp'),
                                    validate_size=not is_garden)
        if is_garden:
            e0 = new_e[0]
            assert struct.unpack_from(
                '<i', e0['prefix'], len(e0['prefix']) - 31)[0] \
                == 55 + e0['payload'], table
        assert struct.unpack_from('<q', raw, 16)[0] == len(raw) - 49
        assert struct.unpack_from('<q', raw, 53)[0] == len(raw) - 102
        assert struct.unpack_from('<i', raw, 33)[0] == \
            struct.unpack_from(
                '<i', open(rel(src, table, 'uexp'), 'rb').read(), 33)[0]
        assert len(new_e) == len(old_e), table
        # diff vs base: só DevilProfile, só índices requebrados,
        # e só quebras/espaços (texto normalizado idêntico)
        diffs = [i for i in range(len(new_e))
                 if new_e[i]['text'] != old_e[i]['text']]
        if table == 'DevilProfile':
            assert set(diffs) == set(repl), (table, diffs[:10])
            for i in diffs:
                assert ' '.join(new_e[i]['text'].split()) == \
                    ' '.join(old_e[i]['text'].split()), i
            # todo perfil traduzido dentro do teto (cabeçalhos
            # de Efeito em Cadeia incluídos: são curtos)
            for i in traduzidos:
                for j, l in enumerate(
                        new_e[i]['text'].split('\n')):
                    # cabeçalho de Efeito em Cadeia pode passar
                    # de 34 caracteres se couber na largura
                    # (ex.: "Brasão da Ordem: Florescer
                    # Glacial:", 35 caracteres / 16,67 em)
                    if not (j < 2 and l.rstrip().endswith(':')):
                        assert len(l) <= MAX_CARACTERES, (i, l)
                    assert largura(l) <= LARGURA_MAX_EM + 1e-9, \
                        (i, l, largura(l))
            # nativos byte a byte como na base
            for i in range(len(new_e)):
                if i not in traduzidos:
                    assert new_e[i]['text'] == old_e[i]['text'], i
            if dst == 'build/final-v10':
                assert 1061 in repl  # Remiel, foto de 2026-12-27
            report['maior_linha_depois'] = max(
                len(l) for i in traduzidos
                for l in new_e[i]['text'].split('\n'))
            report['maior_largura_depois_em'] = round(max(
                largura(l) for i in traduzidos
                for l in new_e[i]['text'].split('\n')), 2)
        else:
            assert not diffs, (table, diffs[:10])
        # hashes intactos, reais/placeholders intactos
        assert [e['hash'] for e in new_e] == [e['hash'] for e in old_e]
        assert [real(e['text']) for e in new_e] == \
            [real(e['text']) for e in old_e], table
        # SerialSize no .uasset
        u = open(rel(dst, table, 'uasset'), 'rb').read()
        assert struct.pack('<q', len(raw) - 4) in u, table
        # todo FName dentro do name map
        names = name_map(rel(dst, table, 'uasset'))
        fnames = TagParser(raw, names).run()
        bad = [(pos, idx) for pos, idx, num, kind in fnames
               if not 0 <= idx < len(names)]
        assert not bad, (table, bad[:10])
        report['tabelas'][table] = {
            'entries': len(new_e), 'size_uexp': len(raw),
            'name_map': len(names), 'fnames': len(fnames),
            'fname_max_idx': max(idx for _, idx, _, _ in fnames),
            'fnames_fora_do_mapa': 0, 'validado': True,
        }
        print(f'  {table} validado: {len(new_e)} entradas, '
              f'{len(fnames)} FNames no mapa de {len(names)}')

    # arquivos alterados vs base: só DevilProfile uexp+uasset
    changed = []
    for table in tables + GARDEN:
        for ext in ('uexp', 'uasset'):
            if open(rel(src, table, ext), 'rb').read() != \
               open(rel(dst, table, ext), 'rb').read():
                changed.append(f'{table}.{ext}')
    # .uasset só muda se o tamanho da .uexp mudar (na antiga a
    # requebra trocou espaço por \n e o tamanho ficou idêntico)
    assert 'DevilProfile.uexp' in changed
    assert set(changed) <= {'DevilProfile.uasset',
                            'DevilProfile.uexp'}, changed
    report['diff_vs_base'] = changed
    report['arquivos'] = {}
    for root, _, files in os.walk(dst):
        for f in sorted(files):
            if f == build['info']:
                continue
            p = os.path.join(root, f)
            report['arquivos'][os.path.relpath(p, dst)] = {
                'size': os.path.getsize(p),
                'md5': hashlib.md5(open(p, 'rb').read()).hexdigest()}
    json.dump(report, open(f"{dst}/{build['info']}", 'w'),
              ensure_ascii=False, indent=1)
    print(f"{dst} pronta e validada: {len(repl)} perfis corrigidos, "
          f"maior linha {report['maior_linha_antes']} -> "
          f"{report['maior_linha_depois']}")
