#!/usr/bin/env python3
"""Gera build/final-v6: tradução completa restante (autorizado
2026-12-27: "Corrige e já segue para o próximo lote. Traduz logo tudo").

Entradas:
- build/final-v5/ como base das tabelas já prontas (CharacterName, DevilRace,
  ItemHelpMess copiadas; DevilProfile e SkillName recebem as traduções
  restantes sobre a v5).
- ItemName reconstruída da base oficial pt com as traduções da v5 e a
  correção "Essência de Albiont" -> "Essência de Albion" (índice 416).
- traducoes/v6/*.json: perfis-lote1..6 (263 DevilProfile),
  skillname.json (215 SkillName 950+), skillhelp-parte1/2 (371
  SkillHelpMess), loading-garden.json (45 LoadingMess + 13 GardenSpeech
  índice 0 = cópia do pt oficial índice 2).
- oficial-pt/ e mod-en/: fontes pt oficial (FModel) e mod en das tabelas
  novas (SkillHelpMess, LoadingMess, GardenSpeech/).

Técnica v3/v4/v5: mescla sobre base pt oficial; slot exato com padding
quando cabe, comprimento livre com Size (offset_hash-31 = 55+payload)
quando não cabe; cabeçalho offsets 16/53, contagem offset 33 ao anexar
(SkillHelpMess 950 -> 2000), SerialSize do .uasset oficial pt.
"""
import hashlib, json, os, re, shutil, struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)
os.makedirs('build/final-v6/GardenSpeech', exist_ok=True)
PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
PH = re.compile(r'^(NOT ?USED|.*_ID_\d+.*|.*_NAME_\d+$|DUMMY)', re.I)
real = lambda t: bool(t.strip()) and not PH.match(t.strip())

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

def patch_uasset(src_uasset, src_uexp_size, dst, new_uexp_size):
    u = bytearray(open(src_uasset, 'rb').read())
    hits = [i for i in range(len(u) - 8)
            if struct.unpack_from('<q', u, i)[0] == src_uexp_size - 4]
    assert len(hits) == 1, (src_uasset, hits)
    struct.pack_into('<q', u, hits[0], new_uexp_size - 4)
    open(dst, 'wb').write(bytes(u))
    return hits[0]

def build(base_entries, base_tail, mod_entries, translations, count_override=None):
    """translations: dict idx(int)->pt. Anexa entradas do mod além da base."""
    out_entries, slot, livre = [], [], []
    for i, e in enumerate(base_entries):
        if i in translations:
            prefix, field, modo = inject(e, translations[i])
            (slot if modo == 'slot' else livre).append(i)
            out_entries.append((prefix, e['hashfield'], field))
        else:
            out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
    appended = []
    for i in range(len(base_entries), len(mod_entries)):
        e = mod_entries[i]
        if i in translations:
            prefix, field, modo = inject(e, translations[i])
            (slot if modo == 'slot' else livre).append(i)
            out_entries.append((prefix, e['hashfield'], field))
        else:
            out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
        appended.append(i)
    count = count_override if count_override is not None else max(len(base_entries), len(mod_entries))
    data = assemble(out_entries, base_tail, count)
    return data, slot, livre, appended

def load_trad(files, table):
    trad = {}
    for f in files:
        d = json.load(open(f'traducoes/v6/{f}'))
        for idx, v in d[table].items():
            i = int(idx)
            if i in trad:
                # SkillHelpMess: parte1 cobriu 0-999 e parte2 950-1231
                # (corte do inventário rotulado errado); overlap 950-999
                # fica com a parte2, consistente com o restante anexado.
                assert trad[i]['en'] == v['en'], (f, table, i)
            trad[i] = v
    return trad

def check_en(trad, mod_entries, table):
    for i, v in trad.items():
        assert mod_entries[i]['text'] == v['en'], (table, i, mod_entries[i]['text'][:80], v['en'][:80])
        assert v['pt'].strip(), (table, i)
        # tags preservadas
        assert re.findall(r'<[^>]+>', v['en']) == re.findall(r'<[^>]+>', v['pt']), (table, i)

report = {'tabelas': {}}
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
PAK_PREFIX = r'Project\Content\L10N\pt\Blueprints\Gamedata\BinTable' + '\\'

def register(table, data, extra):
    info = {'pak_path': PAK_PREFIX + PAK[table] + '.uexp/.uasset',
            'size_uexp': len(data)}
    info.update(extra)
    report['tabelas'][table] = info
    print(table, len(data), 'bytes;', extra.get('entries'), 'entradas;',
          'traduzidos', extra.get('traduzidos'))

# ---------- cópias v5 ----------
for table in ['CharacterName', 'DevilRace', 'ItemHelpMess']:
    for ext in ['uexp', 'uasset']:
        shutil.copyfile(f'build/final-v5/{table}.{ext}', f'build/final-v6/{table}.{ext}')
    _, e, _ = parse(f'build/final-v6/{table}.uexp')
    register(table, open(f'build/final-v6/{table}.uexp', 'rb').read(),
             {'copia_v5': True, 'entries': len(e), 'traduzidos': 0})

# ---------- ItemName: v5 + correção Albion ----------
ITEM_TRAD = {
    114: ('Sudarshana', 'Sudarshana'),
    115: ('Sahasrara', 'Sahasrara'),
    116: ('Trishula', 'Trishula'),
    414: ("Huangdi's Essence", 'Essência de Huangdi'),
    415: ("Vishnu's Essence", 'Essência de Vishnu'),
    416: ("Albiont's Essence", 'Essência de Albion'),
    417: ("Susano-o's Essence", 'Essência de Susano-o'),
    612: ("Lucifer's Essence", 'Essência de Lúcifer'),
    613: ("Satan's Essence", 'Essência de Satã'),
    614: ("Tiamat's Essence", 'Essência de Tiamat'),
    615: ("Pangu's Essence", 'Essência de Pangu'),
}
_, pt, tail = parse('oficial-pt/ItemName.uexp')
_, mod, _ = parse('mod-en/ItemName.uexp')
hole = [i for i in range(len(mod)) if real(mod[i]['text']) and (i >= len(pt) or not real(pt[i]['text']))]
assert hole == sorted(ITEM_TRAD), hole
for i, (en, _) in ITEM_TRAD.items():
    assert mod[i]['text'] == en
data, slot, livre, app = build(pt, tail, mod, {i: v[1] for i, v in ITEM_TRAD.items()})
open('build/final-v6/ItemName.uexp', 'wb').write(data)
off = patch_uasset('oficial-pt/ItemName.uasset', os.path.getsize('oficial-pt/ItemName.uexp'),
                   'build/final-v6/ItemName.uasset', len(data))
register('ItemName', data, {'entries': len(mod), 'traduzidos': len(ITEM_TRAD),
                            'slot_exato': slot, 'comprimento_livre': livre,
                            'correcao_albion_idx': 416, 'uasset_serialsize_offset': off})

# ---------- DevilProfile: 263 perfis sobre a v5 ----------
trad = load_trad([f'perfis-lote{n}.json' for n in range(1, 7)], 'DevilProfile')
_, base, tail = parse('build/final-v5/DevilProfile.uexp')
_, mod, _ = parse('mod-en/DevilProfile.uexp')
_, pt, _ = parse('oficial-pt/DevilProfile.uexp')
check_en(trad, mod, 'DevilProfile')
assert len(trad) == 263, len(trad)
data, slot, livre, app = build(base, tail, mod, {i: v['pt'] for i, v in trad.items()})
open('build/final-v6/DevilProfile.uexp', 'wb').write(data)
off = patch_uasset('oficial-pt/DevilProfile.uasset', os.path.getsize('oficial-pt/DevilProfile.uexp'),
                   'build/final-v6/DevilProfile.uasset', len(data))
register('DevilProfile', data, {'entries': len(base), 'traduzidos': len(trad),
                                'slot_exato': len(slot), 'comprimento_livre': len(livre),
                                'uasset_serialsize_offset': off})

# ---------- SkillName: 215 nomes sobre a v5 ----------
trad = load_trad(['skillname.json'], 'SkillName')
_, base, tail = parse('build/final-v5/SkillName.uexp')
_, mod, _ = parse('mod-en/SkillName.uexp')
check_en(trad, mod, 'SkillName')
assert len(trad) == 215, len(trad)
data, slot, livre, app = build(base, tail, mod, {i: v['pt'] for i, v in trad.items()})
open('build/final-v6/SkillName.uexp', 'wb').write(data)
off = patch_uasset('oficial-pt/SkillName.uasset', os.path.getsize('oficial-pt/SkillName.uexp'),
                   'build/final-v6/SkillName.uasset', len(data))
register('SkillName', data, {'entries': len(base), 'traduzidos': len(trad),
                             'slot_exato': len(slot), 'comprimento_livre': len(livre),
                             'uasset_serialsize_offset': off})

# ---------- SkillHelpMess: base pt + anexadas do mod ----------
trad = load_trad(['skillhelp-parte1.json', 'skillhelp-parte2.json'], 'SkillHelpMess')
_, pt, pt_tail = parse('oficial-pt/SkillHelpMess.uexp')
_, mod, mod_tail = parse('mod-en/SkillHelpMess.uexp')
check_en(trad, mod, 'SkillHelpMess')
assert len(trad) == 371, len(trad)
hole = [i for i in range(len(mod)) if real(mod[i]['text']) and (i >= len(pt) or not real(pt[i]['text']))]
assert hole == sorted(trad), (len(hole), len(trad))
data, slot, livre, app = build(pt, mod_tail, mod, {i: v['pt'] for i, v in trad.items()})
open('build/final-v6/SkillHelpMess.uexp', 'wb').write(data)
off = patch_uasset('oficial-pt/SkillHelpMess.uasset', os.path.getsize('oficial-pt/SkillHelpMess.uexp'),
                   'build/final-v6/SkillHelpMess.uasset', len(data))
register('SkillHelpMess', data, {'entries': len(mod), 'pt_entries': len(pt),
                                 'traduzidos': len(trad), 'anexadas': len(app),
                                 'slot_exato': len(slot), 'comprimento_livre': len(livre),
                                 'uasset_serialsize_offset': off})

# ---------- LoadingMess ----------
lg = json.load(open('traducoes/v6/loading-garden.json'))
trad = {int(i): v for i, v in lg['LoadingMess'].items()}
_, pt, tail = parse('oficial-pt/LoadingMess.uexp')
_, mod, _ = parse('mod-en/LoadingMess.uexp')
check_en(trad, mod, 'LoadingMess')
assert len(trad) == 45, len(trad)
hole = [i for i in range(len(mod)) if real(mod[i]['text']) and (i >= len(pt) or not real(pt[i]['text']))]
assert hole == sorted(trad), (len(hole), len(trad))
data, slot, livre, app = build(pt, tail, mod, {i: v['pt'] for i, v in trad.items()})
open('build/final-v6/LoadingMess.uexp', 'wb').write(data)
off = patch_uasset('oficial-pt/LoadingMess.uasset', os.path.getsize('oficial-pt/LoadingMess.uexp'),
                   'build/final-v6/LoadingMess.uasset', len(data))
register('LoadingMess', data, {'entries': max(len(pt), len(mod)), 'traduzidos': len(trad),
                               'anexadas': app, 'slot_exato': len(slot),
                               'comprimento_livre': len(livre),
                               'uasset_serialsize_offset': off})

# ---------- GardenSpeech: índice 0 = pt oficial índice 2 ----------
garden = lg['GardenSpeech']
assert len(garden) == 13, len(garden)
for name, entries_trad in sorted(garden.items()):
    trad = {int(i): v for i, v in entries_trad.items()}
    pt_raw, pt, tail = parse(f'oficial-pt/GardenSpeech/{name}.uexp', validate_size=False)
    _, mod, _ = parse(f'mod-en/GardenSpeech/{name}.uexp', validate_size=False)
    msg_count = struct.unpack_from('<i', pt_raw, 33)[0]  # mensagens, não páginas
    check_en(trad, mod, name)
    for i, v in trad.items():
        assert v['pt'] == pt[2]['text'].rstrip() or v['pt'] == pt[2]['text'], (name, i)
    # 008_Girl: pt oficial fundiu mod 75+76 (pt 103 vs mod 104 entradas);
    # não anexar além da base pt, só injetar o índice 0.
    data, slot, livre, app = build(pt, tail, mod[:len(pt)], {i: v['pt'] for i, v in trad.items()}, count_override=msg_count)
    open(f'build/final-v6/GardenSpeech/{name}.uexp', 'wb').write(data)
    off = patch_uasset(f'oficial-pt/GardenSpeech/{name}.uasset',
                       os.path.getsize(f'oficial-pt/GardenSpeech/{name}.uexp'),
                       f'build/final-v6/GardenSpeech/{name}.uasset', len(data))
    PAK[name] = 'Garden\\SpeechType\\' + name
    register(name, data, {'entries': len(pt), 'mensagens': msg_count, 'traduzidos': len(trad),
                          'anexadas': app, 'uasset_serialsize_offset': off})

# ---------------- Validações ----------------
# (tabela, caminho v6, caminho mod en, caminho pt oficial ou None)
CHECKS = [
    ('CharacterName', 'build/final-v6/CharacterName.uexp', 'mod-en/CharacterName.uexp', 'oficial-pt/CharacterName.uexp'),
    ('DevilRace', 'build/final-v6/DevilRace.uexp', 'mod-en/DevilRace.uexp', 'oficial-pt/DevilRace.uexp'),
    ('ItemName', 'build/final-v6/ItemName.uexp', 'mod-en/ItemName.uexp', 'oficial-pt/ItemName.uexp'),
    ('ItemHelpMess', 'build/final-v6/ItemHelpMess.uexp', 'mod-en/ItemHelpMess.uexp', 'oficial-pt/ItemHelpMess.uexp'),
    ('DevilProfile', 'build/final-v6/DevilProfile.uexp', 'mod-en/DevilProfile.uexp', 'oficial-pt/DevilProfile.uexp'),
    ('SkillName', 'build/final-v6/SkillName.uexp', 'mod-en/SkillName.uexp', 'oficial-pt/SkillName.uexp'),
    ('SkillHelpMess', 'build/final-v6/SkillHelpMess.uexp', 'mod-en/SkillHelpMess.uexp', 'oficial-pt/SkillHelpMess.uexp'),
    ('LoadingMess', 'build/final-v6/LoadingMess.uexp', 'mod-en/LoadingMess.uexp', 'oficial-pt/LoadingMess.uexp'),
] + [(name, f'build/final-v6/GardenSpeech/{name}.uexp', f'mod-en/GardenSpeech/{name}.uexp',
      f'oficial-pt/GardenSpeech/{name}.uexp') for name in sorted(garden)]

for table, v6_path, mod_path, pt_path in CHECKS:
    raw = open(v6_path, 'rb').read()
    is_garden = table.startswith('GardenSpeechMsg_')
    _, v6, _ = parse(v6_path, validate_size=not is_garden)
    _, mod_e, _ = parse(mod_path, validate_size=not is_garden)
    pt_raw, pt_e, _ = parse(pt_path, validate_size=not is_garden)
    if is_garden:
        # Size da página 0 (mensagem de página única injetada) válido
        assert struct.unpack_from('<i', v6[0]['prefix'], len(v6[0]['prefix']) - 31)[0] == 55 + v6[0]['payload'], table
    assert struct.unpack_from('<q', raw, 16)[0] == len(raw) - 49, table
    assert struct.unpack_from('<q', raw, 53)[0] == len(raw) - 102, table
    expected_count = struct.unpack_from('<i', pt_raw, 33)[0] if is_garden else len(v6)
    assert struct.unpack_from('<i', raw, 33)[0] == expected_count, table
    if table.startswith('GardenSpeechMsg_'):
        assert len(v6) == len(pt_e), (table, len(v6), len(pt_e))
    else:
        assert len(v6) == max(len(mod_e), len(pt_e)), (table, len(v6), len(mod_e), len(pt_e))
    # zero buraco onde o mod tem texto real (Garden: só até a base pt;
    # 008_Girl tem deslocamento por fusão oficial, ver relatório)
    lim = min(len(mod_e), len(v6))
    buracos = [i for i in range(lim) if real(mod_e[i]['text']) and not real(v6[i]['text'])]
    if table == 'GardenSpeechMsg_008_Girl':
        buracos = [i for i in buracos if i != 80]  # falso buraco: já traduzido no pt 79
    assert not buracos, (table, buracos[:10])
    # nativos pt byte a byte onde pt é real; DevilProfile/SkillName já
    # traziam da v5 traduções sobre índices nativos (Chain Effect etc.),
    # então nelas o diff válido é só vs build/final-v5 nos índices traduzidos.
    if table in ('DevilProfile', 'SkillName'):
        _, base_e, _ = parse(f'build/final-v5/{table}.uexp')
        if table == 'DevilProfile':
            expected = set(load_trad([f'perfis-lote{n}.json' for n in range(1, 7)], table))
        else:
            expected = set(load_trad(['skillname.json'], table))
        diffs = [i for i in range(len(base_e))
                 if v6[i]['textfield'] != base_e[i]['textfield']
                 or v6[i]['hashfield'] != base_e[i]['hashfield']]
        assert set(diffs) <= expected, (table, diffs[:10])
        # nativos pt fora dos traduzidos e iguais na v5 continuam iguais
        nat_diff = [i for i in range(len(pt_e)) if real(pt_e[i]['text'])
                    and i not in expected
                    and base_e[i]['textfield'] == pt_e[i]['textfield']
                    and v6[i]['textfield'] != pt_e[i]['textfield']]
        assert not nat_diff, (table, nat_diff[:10])
    else:
        nat_diff = [i for i in range(len(pt_e)) if real(pt_e[i]['text'])
                    and (v6[i]['textfield'] != pt_e[i]['textfield']
                         or v6[i]['hashfield'] != pt_e[i]['hashfield'])]
        assert not nat_diff, (table, nat_diff[:10])
    # SerialSize no uasset
    u_path = v6_path[:-5] + '.uasset'
    u = open(u_path, 'rb').read()
    assert struct.pack('<q', len(raw) - 4) in u, table
    # tags preservadas vs mod
    # tags: só nos índices do buraco mod-only (nativos pt oficiais podem
    # omitir tags que o mod en traz; isso é do jogo base, não nosso)
    hole_idx = [i for i in range(min(len(mod_e), len(v6)))
                if real(mod_e[i]['text']) and (i >= len(pt_e) or not real(pt_e[i]['text']))]
    for i in hole_idx:
        assert re.findall(r'<[^>]+>', mod_e[i]['text']) == re.findall(r'<[^>]+>', v6[i]['text']), (table, i)
    report['tabelas'][table]['validado'] = True
    report['tabelas'][table]['buracos'] = 0
    print(table, 'validado:', len(v6), 'entradas, buracos 0, nativos pt intactos')

# Albion conferida
_, item6, _ = parse('build/final-v6/ItemName.uexp')
assert item6[416]['text'].rstrip() == 'Essência de Albion', item6[416]['text']
print('ItemName 416 =', item6[416]['text'].rstrip())

report['arquivos'] = {}
for root, _, files in os.walk('build/final-v6'):
    for f in sorted(files):
        p = os.path.join(root, f)
        rel = os.path.relpath(p, 'build/final-v6')
        report['arquivos'][rel] = {'size': os.path.getsize(p),
                                   'md5': hashlib.md5(open(p, 'rb').read()).hexdigest()}
        print(rel, report['arquivos'][rel]['size'], report['arquivos'][rel]['md5'])

json.dump(report, open('build/final-v6/build-info-v6.json', 'w'), ensure_ascii=False, indent=1)
print('build/final-v6 pronta e validada')
