#!/usr/bin/env python3
"""Gera build/final-v3: mescla tabelas oficiais pt + conteúdo novo do mod traduzido.

Base = tabela oficial pt (oficial-pt/, exportada via FModel).
Injeta só o conteúdo novo do mod já traduzido (66 perfis, nomes de skills,
16 nomes de demônios novos). Todo o resto fica como o oficial pt.

Alinhamento (verificado 2026-12-27):
- DevilProfile oficial pt: 1201 entradas, mesmo nº do mod; índices alinham
  (vizinhos correspondem). 30 dos 66 perfis caem em slots NOT USED no pt,
  36 em perfis pt reais (Chain Effect sobre demônios base).
- CharacterName oficial pt: 1290 entradas, mesmo nº do mod; 1119-1134 são
  NOT USED no pt (nomes novos entram aí). Nativo ex.: 56 = "Grã-Pixie".
- SkillName oficial pt: só 950 entradas contra 2000 do mod. Índices 0-949
  alinham; 950-1999 precisam ser ANEXADOS a partir da tabela do mod
  (prefixo+hash+texto), com os nomes traduzidos onde aplicável. Campo de
  contagem de entradas no cabeçalho: int32 no offset 33 (950 -> 2000;
  conferido: mod=2000, oficial=950; nas outras tabelas contagens iguais).
- Hashes diferem entre idiomas (0 iguais no mesmo índice) e não são
  validados contra o texto (v2 mudou textos mantendo hash e passou):
  mantemos o hash da tabela base de cada entrada.

Técnica por entrada injetada:
- Slot exato quando a tradução (com acentos, UTF-16 se preciso) cabe no
  payload do slot com paridade compatível: padding de espaços dentro da
  string, payload idêntico, Size (offset_hash-31) intacto.
- Comprimento livre quando não cabe: texto completo com acentos e Size da
  entrada atualizado (Size = 55 + payload). NÃO validado em jogo ainda —
  entradas assim vão listadas em build-info-v3.json.
- Cabeçalho: offsets 16 (=tam-49) e 53 (=tam-102) atualizados se o tamanho
  mudar; SerialSize do .uasset (=tam_uexp-4) idem.

SkillName: 8 índices (700-703, 708, 825, 888, 906) já têm nome oficial pt
para a mesma skill Qadištu (ex.: "Mandato das Qadištu"); mantemos o oficial
em vez da nossa tradução. Injetados: 70 dos 78 nomes.
"""
import json, os, re, struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)
os.makedirs('build/final-v3', exist_ok=True)
PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
KEEP_OFFICIAL_SKILL = [700, 701, 702, 703, 708, 825, 888, 906]

def parse(path, validate_size=True):
    d = open(path, 'rb').read()
    ms = list(PAT.finditer(d))
    entries = []
    prev_end = 0
    for m in ms:
        lf = struct.unpack_from('<i', d, m.end())[0]
        payload = abs(lf) * (2 if lf < 0 else 1)
        text_end = m.end() + 4 + payload
        raw = d[m.end() + 4:text_end - (2 if lf < 0 else 1)]
        entries.append({
            'prefix': d[prev_end:m.start()],          # tags da entrada (429B; 1ª: cabeçalho 195B)
            'hashfield': d[m.start():m.end()],        # len 33 + hash + NUL
            'hash': m.group(1).decode(),
            'lf': lf, 'payload': payload,
            'text': raw.decode('utf-16-le' if lf < 0 else 'ascii'),
            'textfield': d[m.end():text_end],
        })
        prev_end = text_end
    tail = d[prev_end:]
    assert len(tail) == 336, (path, len(tail))
    for e in entries:
        if validate_size:
            assert struct.unpack_from('<i', e['prefix'], len(e['prefix']) - 31)[0] == 55 + e['payload']
    return d, entries, tail

def encode(text):
    if all(ord(c) < 128 for c in text):
        b = text.encode('ascii') + b'\x00'
        return struct.pack('<i', len(b)) + b
    b = text.encode('utf-16-le') + b'\x00\x00'
    return struct.pack('<i', -(len(text) + 1)) + b

def inject(entry, text):
    """Retorna (prefix, textfield, modo). modo: 'slot' ou 'livre'."""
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
    open(f'build/final-v3/{table}.uasset', 'wb').write(bytes(u))
    return hits[0]

lote = json.load(open('traducoes/lote-inicial.json'))
info = {tb: {'translated': sorted(map(int, lote[tb]))}
        for tb in ('DevilProfile', 'SkillName')}
report = {}

# ---------------- DevilProfile ----------------
_, pt, tail = parse('oficial-pt/DevilProfile.uexp')
out_entries, slot, livre = [], [], []
for i, e in enumerate(pt):
    if i in info['DevilProfile']['translated']:
        prefix, field, modo = inject(e, lote['DevilProfile'][str(i)])
        (slot if modo == 'slot' else livre).append(i)
        out_entries.append((prefix, e['hashfield'], field))
    else:
        out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
data = assemble(out_entries, tail, len(pt))
open('build/final-v3/DevilProfile.uexp', 'wb').write(data)
report['DevilProfile'] = {'orig_pt_size': 754310, 'size': len(data),
                          'entries': len(pt), 'slot_exato': slot,
                          'comprimento_livre': livre,
                          'uasset_serialsize_offset': patch_uasset('DevilProfile', len(data))}
print('DevilProfile v3', len(data), 'bytes; slot', len(slot), 'livre', len(livre))

# ---------------- SkillName ----------------
_, pt, tail = parse('oficial-pt/SkillName.uexp')
_, mod, mod_tail = parse('mod-en/SkillName.uexp')
translated = [i for i in info['SkillName']['translated']
              if i not in KEEP_OFFICIAL_SKILL]
out_entries, slot, livre = [], [], []
for i, e in enumerate(pt):
    if i in translated:
        prefix, field, modo = inject(e, lote['SkillName'][str(i)])
        (slot if modo == 'slot' else livre).append(i)
        out_entries.append((prefix, e['hashfield'], field))
    else:
        out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
for i in range(len(pt), len(mod)):
    e = mod[i]
    if i in translated:
        prefix, field, modo = inject(e, lote['SkillName'][str(i)])
        (slot if modo == 'slot' else livre).append(i)
        out_entries.append((prefix, e['hashfield'], field))
    else:
        out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
data = assemble(out_entries, mod_tail, len(mod))
open('build/final-v3/SkillName.uexp', 'wb').write(data)
report['SkillName'] = {'orig_pt_size': 468985, 'size': len(data),
                       'entries': len(mod), 'anexadas_do_mod': len(mod) - len(pt),
                       'slot_exato': slot, 'comprimento_livre': livre,
                       'mantidos_oficial_pt': KEEP_OFFICIAL_SKILL,
                       'uasset_serialsize_offset': patch_uasset('SkillName', len(data))}
print('SkillName v3', len(data), 'bytes;', len(mod), 'entradas; slot',
      len(slot), 'livre', len(livre), 'oficial mantido', len(KEEP_OFFICIAL_SKILL))

# ---------------- CharacterName ----------------
_, pt, tail = parse('oficial-pt/CharacterName.uexp')
out_entries, slot, livre = [], [], []
for i, e in enumerate(pt):
    if 1119 <= i <= 1134:
        prefix, field, modo = inject(e, lote['CharacterName'][str(i)])
        (slot if modo == 'slot' else livre).append(i)
        out_entries.append((prefix, e['hashfield'], field))
    else:
        out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
data = assemble(out_entries, tail, len(pt))
open('build/final-v3/CharacterName.uexp', 'wb').write(data)
report['CharacterName'] = {'orig_pt_size': 630676, 'size': len(data),
                           'entries': len(pt), 'slot_exato': slot,
                           'comprimento_livre': livre,
                           'uasset_serialsize_offset': patch_uasset('CharacterName', len(data))}
print('CharacterName v3', len(data), 'bytes; slot', len(slot), 'livre', len(livre))

json.dump(report, open('build/final-v3/build-info-v3.json', 'w'),
          ensure_ascii=False, indent=1)
print('build/final-v3 pronta')
