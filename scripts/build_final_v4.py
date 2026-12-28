#!/usr/bin/env python3
"""Gera build/final-v4: correção do bug "Jack Frost" da v3.

Causa raiz (investigação 2026-12-27): a v3 injetou só 16 nomes sobre a base
oficial pt, mas o mod preenche centenas de slots que no pt são NOT USED.
Os restantes ficaram NOT USED na v3 e o jogo exibe fallback "Jack Frost"
(ex.: Mahamayuri 63, Krishna 187). Buraco: CharacterName 274 nomes,
DevilProfile 263 perfis, SkillName 156 nomes (0-949).

V4 (autorizada: "Corrige tudo: nomes, skills e perfis em
inglês por enquanto"), partindo da base oficial pt como a v3:
- CharacterName: injeta TODOS os 290 nomes mod-only (16 da v3 + 274),
  como estão no mod en (nomes próprios). Nativos pt intactos.
- SkillName: v3 (70 nomes traduzidos, 8 Qadištu oficiais mantidos,
  950-1999 anexados do mod) + 156 nomes mod-only de 0-949 traduzidos
  (traducoes/skills-v4.json). As 88 skills duvidosas (1080-1179) ficam
  fora: são >949, já vêm anexadas do mod como na v3.
- DevilProfile: 66 perfis traduzidos (v3) + 263 perfis mod-only com o
  texto EN do mod, interino, sem traduzir. Nativos pt intactos.

Técnica idêntica à v3: slot exato com padding quando cabe; comprimento
livre com Size (offset_hash-31 = 55+payload) atualizado quando não cabe
(validado em jogo na v3). Cabeçalho offsets 16/53, contagem offset 33 e
SerialSize do .uasset oficial atualizados.
"""
import json, os, re, struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)
os.makedirs('build/final-v4', exist_ok=True)
PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
KEEP_OFFICIAL_SKILL = [700, 701, 702, 703, 708, 825, 888, 906]
real = lambda t: not t.startswith('NOT USED')

def parse(path, validate_size=True):
    d = open(path, 'rb').read()
    ms = list(PAT.finditer(d))
    entries, prev_end = [], 0
    for m in ms:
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
    assert len(tail) == 336, (path, len(tail))
    if validate_size:
        for e in entries:
            assert struct.unpack_from('<i', e['prefix'],
                                      len(e['prefix']) - 31)[0] == 55 + e['payload']
    return d, entries, tail

def encode(text):
    if all(ord(c) < 128 for c in text):
        b = text.encode('ascii') + b'\x00'
        return struct.pack('<i', len(b)) + b
    b = text.encode('utf-16-le') + b'\x00\x00'
    return struct.pack('<i', -(len(text) + 1)) + b

def inject(entry, text):
    field = encode(text)
    payload = len(field) - 4
    unit = 2 if any(ord(c) >= 128 for c in text) else 1
    if payload <= entry['payload'] and (entry['payload'] - payload) % unit == 0:
        pad = (entry['payload'] - payload) // unit
        field = encode(text + ' ' * pad)
        assert len(field) - 4 == entry['payload']
        return entry['prefix'], field, 'slot'
    prefix = bytearray(entry['prefix'])
    struct.pack_into('<i', prefix, len(prefix) - 31, 55 + payload)
    return bytes(prefix), field, 'livre'

def assemble(entries_out, tail, count):
    out = bytearray()
    for prefix, hashfield, textfield in entries_out:
        out += prefix + hashfield + textfield
    out += tail
    struct.pack_into('<q', out, 16, len(out) - 49)
    struct.pack_into('<q', out, 53, len(out) - 102)
    struct.pack_into('<i', out, 33, count)
    return bytes(out)

def patch_uasset(table, new_uexp_size):
    u = bytearray(open(f'oficial-pt/{table}.uasset', 'rb').read())
    orig = len(open(f'oficial-pt/{table}.uexp', 'rb').read())
    hits = [i for i in range(len(u) - 8)
            if struct.unpack_from('<q', u, i)[0] == orig - 4]
    assert len(hits) == 1, (table, hits)
    struct.pack_into('<q', u, hits[0], new_uexp_size - 4)
    open(f'build/final-v4/{table}.uasset', 'wb').write(bytes(u))
    return hits[0]

def build(table, pt, tail, injections, appended=None):
    """injections: dict idx->texto sobre a base pt. appended: lista de
    (entry_do_mod, texto_ou_None) para índices além da base pt."""
    out_entries, slot, livre = [], [], []
    for i, e in enumerate(pt):
        if i in injections:
            prefix, field, modo = inject(e, injections[i])
            (slot if modo == 'slot' else livre).append(i)
            out_entries.append((prefix, e['hashfield'], field))
        else:
            out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
    n_appended = 0
    if appended:
        for j, (e, text) in enumerate(appended):
            i = len(pt) + j
            if text is not None:
                prefix, field, modo = inject(e, text)
                (slot if modo == 'slot' else livre).append(i)
                out_entries.append((prefix, e['hashfield'], field))
            else:
                out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
            n_appended += 1
    data = assemble(out_entries, tail, len(pt) + n_appended)
    open(f'build/final-v4/{table}.uexp', 'wb').write(data)
    return data, slot, livre

lote = json.load(open('traducoes/lote-inicial.json'))
info = {tb: {'translated': sorted(map(int, lote[tb]))}
        for tb in ('DevilProfile', 'SkillName')}
report = {}

# ---------------- CharacterName: 290 nomes mod-only ----------------
_, pt, tail = parse('oficial-pt/CharacterName.uexp')
_, mod, _ = parse('mod-en/CharacterName.uexp')
mod_only = [i for i in range(len(pt)) if not real(pt[i]['text']) and real(mod[i]['text'])]
assert len(mod_only) == 290, len(mod_only)
assert 63 in mod_only and 187 in mod_only
injections = {i: mod[i]['text'] for i in mod_only}
data, slot, livre = build('CharacterName', pt, tail, injections)
report['CharacterName'] = {'size': len(data), 'entries': len(pt),
                           'injetados_mod_only': len(mod_only),
                           'slot_exato': slot, 'comprimento_livre': livre,
                           'uasset_serialsize_offset': patch_uasset('CharacterName', len(data))}
print('CharacterName v4', len(data), 'bytes; injetados', len(mod_only),
      'slot', len(slot), 'livre', len(livre))

# ---------------- DevilProfile: 66 traduzidos + 263 EN interino ----------------
_, pt, tail = parse('oficial-pt/DevilProfile.uexp')
_, mod, _ = parse('mod-en/DevilProfile.uexp')
translated = info['DevilProfile']['translated']
assert len(translated) == 66
mod_only = [i for i in range(len(pt)) if not real(pt[i]['text']) and real(mod[i]['text'])]
en_interino = [i for i in mod_only if i not in translated]
assert len(mod_only) == 293 and len(en_interino) == 263, (len(mod_only), len(en_interino))
injections = {i: lote['DevilProfile'][str(i)] for i in translated}
injections.update({i: mod[i]['text'].rstrip() for i in en_interino})
data, slot, livre = build('DevilProfile', pt, tail, injections)
report['DevilProfile'] = {'size': len(data), 'entries': len(pt),
                          'traduzidos': len(translated),
                          'en_interino': en_interino,
                          'slot_exato': slot, 'comprimento_livre': livre,
                          'uasset_serialsize_offset': patch_uasset('DevilProfile', len(data))}
print('DevilProfile v4', len(data), 'bytes; traduzidos', len(translated),
      'EN interino', len(en_interino), 'slot', len(slot), 'livre', len(livre))

# ---------------- SkillName: v3 + 156 traduzidos ----------------
_, pt, tail = parse('oficial-pt/SkillName.uexp')
_, mod, mod_tail = parse('mod-en/SkillName.uexp')
translated = [i for i in info['SkillName']['translated']
              if i not in KEEP_OFFICIAL_SKILL]
mod_only = [i for i in range(len(pt)) if not real(pt[i]['text']) and real(mod[i]['text'])]
remaining = [i for i in mod_only if i not in translated]
assert len(mod_only) == 162 and len(remaining) == 156, (len(mod_only), len(remaining))
skills_v4 = json.load(open('traducoes/skills-v4.json'))['SkillName']
assert sorted(map(int, skills_v4)) == remaining
for i in remaining:
    assert skills_v4[str(i)]['en'] == mod[i]['text'], (i, skills_v4[str(i)], mod[i]['text'])
injections = {i: lote['SkillName'][str(i)] for i in translated if i < len(pt)}
injections.update({i: skills_v4[str(i)]['pt'] for i in remaining})
appended = [(mod[i], lote['SkillName'][str(i)] if i in translated else None)
            for i in range(len(pt), len(mod))]
data, slot, livre = build('SkillName', pt, mod_tail, injections, appended)
report['SkillName'] = {'size': len(data), 'entries': len(mod),
                       'anexadas_do_mod': len(mod) - len(pt),
                       'traduzidos_v3': len(translated),
                       'traduzidos_v4': remaining,
                       'mantidos_oficial_pt': KEEP_OFFICIAL_SKILL,
                       'slot_exato': slot, 'comprimento_livre': livre,
                       'uasset_serialsize_offset': patch_uasset('SkillName', len(data))}
print('SkillName v4', len(data), 'bytes;', len(mod), 'entradas; v3',
      len(translated), 'v4', len(remaining), 'slot', len(slot), 'livre', len(livre))

# ---------------- Validações ----------------
def validate(table, mod_path, injected_idx):
    raw = open(f'build/final-v4/{table}.uexp', 'rb').read()
    _, v4, _ = parse(f'build/final-v4/{table}.uexp')  # Size=55+payload em 100%
    _, pt_e, _ = parse(f'oficial-pt/{table}.uexp')
    _, mod_e, _ = parse(mod_path)
    assert struct.unpack_from('<q', raw, 16)[0] == len(raw) - 49
    assert struct.unpack_from('<q', raw, 53)[0] == len(raw) - 102
    assert struct.unpack_from('<i', raw, 33)[0] == len(v4)
    u = open(f'build/final-v4/{table}.uasset', 'rb').read()
    off = report[table]['uasset_serialsize_offset']
    assert struct.unpack_from('<q', u, off)[0] == len(raw) - 4
    # zero NOT USED onde o mod tem texto
    buracos = [i for i in range(len(mod_e))
               if real(mod_e[i]['text']) and not real(v4[i]['text'])]
    assert not buracos, (table, buracos[:10])
    # diffs vs pt só nos injetados (índices da base); nativos byte a byte
    diffs = [i for i in range(len(pt_e))
             if v4[i]['textfield'] != pt_e[i]['textfield']
             or v4[i]['hashfield'] != pt_e[i]['hashfield']]
    assert set(diffs) <= set(injected_idx), (table, sorted(set(diffs) - set(injected_idx))[:10])
    for i in range(len(pt_e)):
        if i not in injected_idx:
            # prefixo da 1ª entrada é o cabeçalho (offsets 16/53, contagem 33
            # atualizados de propósito); demais prefixos byte a byte
            if i > 0:
                assert v4[i]['prefix'] == pt_e[i]['prefix']
            assert v4[i]['hashfield'] == pt_e[i]['hashfield']
            assert v4[i]['textfield'] == pt_e[i]['textfield']
    print(table, 'validado: entradas', len(v4), 'diffs vs pt', len(diffs),
          'buracos NOT USED', len(buracos))
    return v4

cn = validate('CharacterName', 'mod-en/CharacterName.uexp',
              set(report['CharacterName']['slot_exato']) | set(report['CharacterName']['comprimento_livre']))
assert cn[63]['text'].rstrip() == 'Mahamayuri', cn[63]['text']
assert cn[187]['text'].rstrip() == 'Krishna', cn[187]['text']
assert cn[56]['text'].rstrip() == 'Grã-Pixie', cn[56]['text']
print('Mahamayuri 63 =', cn[63]['text'].rstrip(), '| Krishna 187 =',
      cn[187]['text'].rstrip(), '| nativo 56 =', cn[56]['text'].rstrip())
validate('DevilProfile', 'mod-en/DevilProfile.uexp',
         set(translated) if False else
         set(info['DevilProfile']['translated']) | set(report['DevilProfile']['en_interino']))
validate('SkillName', 'mod-en/SkillName.uexp',
         {i for i in translated if i < 950} | set(remaining))

json.dump(report, open('build/final-v4/build-info-v4.json', 'w'),
          ensure_ascii=False, indent=1)
print('build/final-v4 pronta e validada')
