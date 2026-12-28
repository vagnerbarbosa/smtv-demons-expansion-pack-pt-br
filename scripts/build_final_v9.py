#!/usr/bin/env python3
"""Gera build/final-v9/ (Sp014, 21 tabelas) e build/final-antiga-v2/ (versão
antiga, 20 tabelas) corrigindo o overflow de texto nos perfis do
compêndio, confirmado em jogo em 2026-12-27 (exemplo: Jack the
Ripper, perfil vazando pra fora da caixa sem quebrar linha).

Regra de quebra (evidência nas tabelas):
- DevilProfile pt oficial: 314 perfis, TODOS com \\n explícito,
  linhas de até 40 caracteres (99% <= 34, mediana 31). A caixa do
  compêndio NÃO quebra sozinha: depende do \\n do texto.
- DevilProfile en do mod: idem, linhas até 46 (típico 35-38).
- Nossas traduções (v8/antiga) tinham parágrafos inteiros numa
  linha só (até 660 caracteres) -> overflow confirmado em jogo.
Correção: só DevilProfile muda. Todo segmento (linha) com mais de
40 caracteres — limite seguro = máximo do pt oficial — é
requebrado em linhas de até 34 (estilo/p99 do pt oficial), sem
mudar o texto além das quebras e dos espaços junto a elas.
Parágrafos (\\n\\n) e linhas já dentro do limite ficam intactos.

Outras tabelas de texto longo, conferidas e SEM correção:
- SkillHelpMess/ItemHelpMess: nenhum \\n em pt oficial, mod en ou
  tradução (linhas únicas de até 163/131 no pt oficial) -> a UI
  dessas descrições quebra sozinha; inserir \\n mudaria o layout.
- LoadingMess: quebras explícitas, máximo 62 = máximo do pt
  oficial nas duas builds.
- GardenSpeech: quebras explícitas, linha visível máxima 67
  (sem tags) = máximo do pt oficial nas duas builds.

Mecânica: comprimento livre com Size em offset_hash-31 =
55+payload, cabeçalho offsets 16/53 e SerialSize recalculados
(técnica validada em jogo desde a v3).
"""
import hashlib, json, os, re, shutil, struct, textwrap

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
PH = re.compile(r'^(NOT ?USED|.*_ID_\d+.*|.*_NAME_\d+$|DUMMY)', re.I)
real = lambda t: bool(t.strip()) and not PH.match(t.strip())
TAG = re.compile(r'<[^>]*>')

LIMITE_SEGURO = 40   # maior linha do DevilProfile pt oficial
LARGURA_QUEBRA = 34  # p99/estilo do DevilProfile pt oficial

GARDEN = ['GardenSpeechMsg_001_Boy', 'GardenSpeechMsg_002_Young',
          'GardenSpeechMsg_003_Hero', 'GardenSpeechMsg_005_Gentle',
          'GardenSpeechMsg_006_Ijin', 'GardenSpeechMsg_007_Oldman',
          'GardenSpeechMsg_008_Girl', 'GardenSpeechMsg_009_Gal',
          'GardenSpeechMsg_010_Lady', 'GardenSpeechMsg_011_Witch',
          'GardenSpeechMsg_012_Beast', 'GardenSpeechMsg_013_Heeho',
          'GardenSpeechMsg_014_Kaijin']

BUILDS = [
    {'src': 'build/final-v8', 'dst': 'build/final-v9',
     'tables': ['CharacterName', 'DevilRace', 'LoadingMess',
                'DevilProfile', 'SkillName', 'SkillHelpMess',
                'ItemName', 'ItemHelpMess'],
     'info': 'build-info-v9.json'},
    {'src': 'build/final-antiga', 'dst': 'build/final-antiga-v2',
     'tables': ['CharacterName', 'DevilRace', 'LoadingMess',
                'DevilProfile', 'SkillName', 'SkillHelpMess',
                'ItemName'],
     'info': 'build-info-antiga-v2.json'},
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
    """Requebra só os segmentos acima do limite seguro."""
    out = []
    for seg in text.split('\n'):
        if len(seg) > LIMITE_SEGURO:
            out.extend(textwrap.wrap(
                seg, LARGURA_QUEBRA, break_long_words=False,
                break_on_hyphens=False))
        else:
            out.append(seg)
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
assert max_line(pt_texts) == LIMITE_SEGURO, max_line(pt_texts)
print(f'DevilProfile pt oficial: {len(pt_texts)} perfis, todos com '
      f'\\n, linha máxima {max_line(pt_texts)}')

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
    _, entries, _ = parse_entries(rel(dst, 'DevilProfile', 'uexp'))
    repl, antes_max = {}, {}
    for i, e in enumerate(entries):
        if not real(e['text']):
            continue
        m = max(len(l) for l in e['text'].split('\n'))
        if m > LIMITE_SEGURO:
            antes_max[i] = m
            repl[i] = requebrar(e['text'])
    old = patch_table(dst, 'DevilProfile', repl)
    print(f'{dst}: {len(repl)} perfis requebrados '
          f'(maior linha antes: {max(antes_max.values())})')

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
            'limite_seguro': LIMITE_SEGURO,
            'largura_quebra': LARGURA_QUEBRA,
            'evidencia': 'DevilProfile pt oficial: todos os perfis '
                         'com \\n explícito, linha máxima 40 '
                         '(99% <= 34); caixa não quebra sozinha',
        },
        'perfis_corrigidos': len(repl),
        'indices_corrigidos': sorted(repl),
        'maior_linha_antes': max(antes_max.values()),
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
                assert max(len(l) for l in
                           new_e[i]['text'].split('\n')) \
                    <= LIMITE_SEGURO, i
            assert 143 in repl  # Jack the Ripper, caso confirmado
            report['maior_linha_depois'] = max_line(
                [e['text'] for e in new_e])
            assert report['maior_linha_depois'] <= LIMITE_SEGURO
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
