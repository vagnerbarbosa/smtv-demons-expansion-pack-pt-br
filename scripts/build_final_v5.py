#!/usr/bin/env python3
"""Gera build/final-v5: lote 1 (DevilRace + ItemName + ItemHelpMess) + cópias v4.

Autorizado em 2026-12-27 ("pode comecar"), após inventário
(inventario/INVENTARIO-2026-12-27.md). Mescla sobre a base pt oficial
(oficial-pt/), técnica v3/v4: slot exato com padding quando cabe;
comprimento livre com Size (offset_hash-31 = 55+payload) quando não cabe.
Cabeçalho offsets 16/53, contagem offset 33 e SerialSize do .uasset
oficial pt atualizados. DevilRace anexa 4 entradas do mod (50-53),
contagem 50 -> 54.

Traduções (terminologia conferida nas tabelas pt oficiais):
- DevilRace: raças em inglês traduzidas no padrão das nativas
  (Herald=Arauto, Divine=Divino, Holy=Celestial, Avian=Alado,
  Deity=Divindade); termos japoneses mantidos como as nativas fazem
  (Megami, Yoma, Genma, Kishin, Kunitsu, Jirae, Jaki mantidos no pt).
  Godly=Sagrado (Divino/Celestial já ocupados por Divine/Holy),
  Tenma/Onmyo mantidos, Summoner=Invocador, Famed=Renomado
  (palavra usada no pt oficial, ItemHelpMess 759), Witch=Bruxa,
  Reaper=Ceifador (ambos usados no DevilProfile pt oficial).
- ItemName: Sudarshana/Sahasrara/Trishula nomes próprios mantidos;
  essências no padrão nativo "Essência de X" (ex.: 311 Khonsu).
  "Albiont" preservado como está no mod (o demônio é Albion, 1024;
  grafia do item no mod é Albiont).
- ItemHelpMess: padrão nativo "Recuperação pequena de PV/PM para
  <item_tgt>." (índices 1/2/6); atributos/nível/turnos naturais.
  Tag <item_tgt> preservada.
"""
import hashlib, json, os, re, shutil, struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)
os.makedirs('build/final-v5', exist_ok=True)
PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
real = lambda t: bool(t.strip()) and not t.startswith('NOT USED')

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
    if validate_size:
        for e in entries:
            assert struct.unpack_from('<i', e['prefix'],
                                      len(e['prefix']) - 31)[0] == 55 + e['payload'], path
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
    open(f'build/final-v5/{table}.uasset', 'wb').write(bytes(u))
    return hits[0]

# idx -> (en esperado no mod, pt)
TRADUCOES = {
    'DevilRace': {
        0: ('Godly', 'Sagrado'),
        1: ('Tenma', 'Tenma'),
        9: ('Onmyo', 'Onmyo'),
        50: ('Summoner', 'Invocador'),
        51: ('Famed', 'Renomado'),
        52: ('Witch', 'Bruxa'),
        53: ('Reaper', 'Ceifador'),
    },
    'ItemName': {
        114: ('Sudarshana', 'Sudarshana'),
        115: ('Sahasrara', 'Sahasrara'),
        116: ('Trishula', 'Trishula'),
        414: ("Huangdi's Essence", 'Essência de Huangdi'),
        415: ("Vishnu's Essence", 'Essência de Vishnu'),
        416: ("Albiont's Essence", 'Essência de Albiont'),
        417: ("Susano-o's Essence", 'Essência de Susano-o'),
        612: ("Lucifer's Essence", 'Essência de Lúcifer'),
        613: ("Satan's Essence", 'Essência de Satã'),
        614: ("Tiamat's Essence", 'Essência de Tiamat'),
        615: ("Pangu's Essence", 'Essência de Pangu'),
    },
    'ItemHelpMess': {
        114: ('Raises all stats of <item_tgt> by 1 rank for 3 turns.',
              'Aumenta todos os atributos de <item_tgt> em 1 nível por 3 turnos.'),
        115: ('Slightly HP and slight MP recovery to <item_tgt>.',
              'Recuperação pequena de PV e PM para <item_tgt>.'),
        116: ('Lowers all stats of <item_tgt> by 1 rank for 3 turns.',
              'Reduz todos os atributos de <item_tgt> em 1 nível por 3 turnos.'),
    },
}

# conferência de terminologia nativa usada nas decisões
_, race_pt, _ = parse('oficial-pt/DevilRace.uexp')
assert race_pt[2]['text'] == 'Arauto' and race_pt[5]['text'] == 'Divino'
assert race_pt[10]['text'] == 'Divindade' and race_pt[13]['text'] == 'Celestial'
assert race_pt[3]['text'] == 'Megami' and race_pt[26]['text'] == 'Kishin'
_, item_pt, _ = parse('oficial-pt/ItemName.uexp')
assert item_pt[311]['text'] == 'Essência de Khonsu'
# nomes de demônio com acento no pt oficial (Lúcifer/Satã): conferir CharacterName
_, cn_pt, _ = parse('oficial-pt/CharacterName.uexp')
cn_texts = {e['text'].strip() for e in cn_pt}
print('CharacterName pt tem Lúcifer:', 'Lúcifer' in cn_texts,
      '| Satã:', 'Satã' in cn_texts,
      '| Lucifer:', 'Lucifer' in cn_texts, '| Satan:', 'Satan' in cn_texts)

report = {}
for table, trad in TRADUCOES.items():
    _, pt, tail = parse(f'oficial-pt/{table}.uexp')
    _, mod, mod_tail = parse(f'mod-en/{table}.uexp')
    # buraco mod-only tem que ser exatamente os índices traduzidos
    hole = [i for i in range(len(mod))
            if real(mod[i]['text']) and (i >= len(pt) or not real(pt[i]['text']))]
    assert hole == sorted(trad), (table, hole, sorted(trad))
    for i, (en, _) in trad.items():
        assert mod[i]['text'] == en, (table, i, mod[i]['text'], en)
    out_entries, slot, livre = [], [], []
    for i, e in enumerate(pt):
        if i in trad:
            prefix, field, modo = inject(e, trad[i][1])
            (slot if modo == 'slot' else livre).append(i)
            out_entries.append((prefix, e['hashfield'], field))
        else:
            out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
    appended = []
    for i in range(len(pt), len(mod)):
        e = mod[i]
        prefix, field, modo = inject(e, trad[i][1])
        (slot if modo == 'slot' else livre).append(i)
        out_entries.append((prefix, e['hashfield'], field))
        appended.append(i)
    # tail: o da base pt; se anexou, conferir que tails são equivalentes
    data = assemble(out_entries, tail, len(mod))
    open(f'build/final-v5/{table}.uexp', 'wb').write(data)
    report[table] = {
        'size': len(data), 'entries': len(mod), 'pt_entries': len(pt),
        'tail_pt': len(tail), 'tail_mod': len(mod_tail),
        'injetados': sorted(trad), 'anexados': appended,
        'slot_exato': slot, 'comprimento_livre': livre,
        'traducoes': {str(i): {'en': en, 'pt': pt_} for i, (en, pt_) in trad.items()},
        'uasset_serialsize_offset': patch_uasset(table, len(data)),
    }
    print(table, 'v5', len(data), 'bytes;', len(mod), 'entradas; injetados',
          len(trad), 'anexados', appended, 'slot', slot, 'livre', livre,
          'tail pt/mod', len(tail), len(mod_tail))

# cópias das 3 tabelas v4
for table in ['CharacterName', 'DevilProfile', 'SkillName']:
    for ext in ['uexp', 'uasset']:
        shutil.copyfile(f'build/final-v4/{table}.{ext}', f'build/final-v5/{table}.{ext}')
    report[table] = {'copia_v4': True,
                     'size': os.path.getsize(f'build/final-v5/{table}.uexp')}

# ---------------- Validações ----------------
for table, trad in TRADUCOES.items():
    raw = open(f'build/final-v5/{table}.uexp', 'rb').read()
    _, v5, _ = parse(f'build/final-v5/{table}.uexp')  # Size=55+payload em 100%
    _, pt_e, _ = parse(f'oficial-pt/{table}.uexp')
    _, mod_e, _ = parse(f'mod-en/{table}.uexp')
    assert struct.unpack_from('<q', raw, 16)[0] == len(raw) - 49
    assert struct.unpack_from('<q', raw, 53)[0] == len(raw) - 102
    assert struct.unpack_from('<i', raw, 33)[0] == len(v5) == len(mod_e)
    u = open(f'build/final-v5/{table}.uasset', 'rb').read()
    off = report[table]['uasset_serialsize_offset']
    assert struct.unpack_from('<q', u, off)[0] == len(raw) - 4
    buracos = [i for i in range(len(mod_e))
               if real(mod_e[i]['text']) and not real(v5[i]['text'])]
    assert not buracos, (table, buracos)
    diffs = [i for i in range(len(pt_e))
             if v5[i]['textfield'] != pt_e[i]['textfield']
             or v5[i]['hashfield'] != pt_e[i]['hashfield']]
    assert set(diffs) <= set(trad), (table, diffs)
    for i in range(len(pt_e)):
        if i not in trad:
            if i > 0:
                assert v5[i]['prefix'] == pt_e[i]['prefix'], (table, i)
            assert v5[i]['hashfield'] == pt_e[i]['hashfield']
            assert v5[i]['textfield'] == pt_e[i]['textfield']
    for i, (en, pt_) in trad.items():
        assert v5[i]['text'].rstrip() == pt_, (table, i, v5[i]['text'])
        assert v5[i]['text'].count('<item_tgt>') == en.count('<item_tgt>')
    print(table, 'validado: entradas', len(v5), 'diffs vs pt', diffs,
          'buracos', len(buracos))

for f in sorted(os.listdir('build/final-v5')):
    p = f'build/final-v5/{f}'
    report.setdefault('arquivos', {})[f] = {
        'size': os.path.getsize(p),
        'md5': hashlib.md5(open(p, 'rb').read()).hexdigest(),
    }
    print(f, report['arquivos'][f]['size'], report['arquivos'][f]['md5'])

json.dump(report, open('build/final-v5/build-info-v5.json', 'w'),
          ensure_ascii=False, indent=1)
print('build/final-v5 pronta e validada')
