#!/usr/bin/env python3
"""Gera build/final-antiga/: tradução pt-BR completa para a versão antiga do
mod Demon Expansion (pak 1,15 GB, 2025-03-09)
em 2026-12-27.

Base: pt oficial mesclado por índice (técnica v3-v8). Textos do
conteúdo da antiga reaproveitam a tradução v8 (Sp014) onde o inglês é
idêntico; onde a antiga difere da Sp014 (16 perfis sem Chain Effect,
18 nomes de skill, 61 descrições sem número de Poder, essências
414/416/615, Yu Narukami/Gorgon), usa traducoes-antiga.json.
Recortes: bloco 958+ fica NOT USED como na antiga; SkillName/
SkillHelpMess só 0-949 (950 entradas, sem anexadas); DevilRace 53
entradas (6 raças novas, sem Reaper); LoadingMess só os 7 textos da
antiga; sem ItemHelpMess (a antiga não tem a tabela), sem
SkillInfoMess (sem buraco vs pt oficial) e sem NameSort (numérica).
GardenSpeech: cópia da v8 (tabelas en da antiga têm os mesmos
tamanhos das da Sp014 nas 13).
"""
import hashlib, json, os, re, shutil, struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)
PAT = re.compile(rb'\x21\x00\x00\x00([0-9A-F]{32})\x00')
PH = re.compile(r'^(NOT ?USED|.*_ID_\d+.*|.*_NAME_\d+$|DUMMY)', re.I)
real = lambda t: bool(t.strip()) and not PH.match(t.strip())

def parse(path, validate_size=True):
    d = open(path, 'rb').read()
    entries, prev_end = [], 0
    for m in PAT.finditer(d):
        lf = struct.unpack_from('<i', d, m.end())[0]
        payload = abs(lf) * (2 if lf < 0 else 1)
        text_end = m.end() + 4 + payload
        raw = d[m.end() + 4:text_end - (2 if lf < 0 else 1)]
        entries.append({
            'prefix': d[prev_end:m.start()], 'hashfield': d[m.start():m.end()],
            'hash': m.group(1).decode(), 'payload': payload,
            'text': raw.decode('utf-16-le' if lf < 0 else 'ascii'),
            'textfield': d[m.end():text_end]})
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
            extra['struct'] = self.fname(p, 'struct_name'); p += 8 + 16
        elif tname == 'BoolProperty':
            p += 1
        elif tname in ('ByteProperty', 'EnumProperty'):
            extra['enum'] = self.fname(p, 'enum_name'); p += 8
        elif tname in ('ArrayProperty', 'SetProperty'):
            extra['inner'] = self.fname(p, 'inner_type'); p += 8
        elif tname == 'MapProperty':
            extra['inner'] = self.fname(p, 'inner_type')
            extra['value_type'] = self.fname(p + 8, 'value_type'); p += 16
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

MANUAL = json.load(open('traducoes/antiga.json'))
# Perfis cujo inglês é idêntico ao do demônio nativo correspondente:
# reusa o pt oficial dele (Baal Zebul=Beelzebub, Kali A, Metatron, Cu A).
PROFILE_COUNTERPART = {185: 81, 872: 190, 945: 241, 954: 36}
# Índices nativos reaproveitados pela antiga com outro conteúdo:
# o pt oficial ali descreve outra skill, então injeta tradução nova.
REPURPOSED = {'SkillName': {190, 337, 883}, 'SkillHelpMess': {190, 337, 883}}

TABLES = {
    'CharacterName': ('mod-en/CharacterName.uexp', r'Common\CharacterName'),
    'DevilProfile': ('mod-en/DevilProfile.uexp', r'Camp\Status\DevilProfile'),
    'SkillName': ('mod-en/SkillName.uexp', r'Battle\Skill\SkillName'),
    'SkillHelpMess': ('mod-en/SkillHelpMess.uexp', r'Battle\Skill\SkillHelpMess'),
    'ItemName': ('mod-en/ItemName.uexp', r'Item\ItemName'),
    'LoadingMess': ('mod-en/LoadingMess.uexp', r'Common\LoadingMess'),
}
GARDEN = ['GardenSpeechMsg_001_Boy', 'GardenSpeechMsg_002_Young',
          'GardenSpeechMsg_003_Hero', 'GardenSpeechMsg_005_Gentle',
          'GardenSpeechMsg_006_Ijin', 'GardenSpeechMsg_007_Oldman',
          'GardenSpeechMsg_008_Girl', 'GardenSpeechMsg_009_Gal',
          'GardenSpeechMsg_010_Lady', 'GardenSpeechMsg_011_Witch',
          'GardenSpeechMsg_012_Beast', 'GardenSpeechMsg_013_Heeho',
          'GardenSpeechMsg_014_Kaijin']
PAK_PREFIX = r'Project\Content\L10N\pt\Blueprints\Gamedata\BinTable' + '\\'

os.makedirs('build/final-antiga/GardenSpeech', exist_ok=True)
report = {'base_mod': 'Demon Expansion versão antiga (pak 1,15 GB, 2025-03-09)',
          'traducao_base': 'build/final-v8 + traducoes-antiga.json', 'tabelas': {}}

def register(table, pak_rel, data, extra):
    info = {'pak_path': PAK_PREFIX + pak_rel + '.uexp/.uasset',
            'size_uexp': len(data)}
    info.update(extra)
    report['tabelas'][table] = info
    print(table, len(data), 'bytes;', extra.get('entries'), 'entradas;',
          'injetados', extra.get('injetados'))

for table, (sp_path, pak_rel) in TABLES.items():
    _, old, _ = parse(f'antiga-en/{table}.uexp')
    _, pt, pt_tail = parse(f'oficial-pt/{table}.uexp')
    _, v8, _ = parse(f'build/final-v8/{table}.uexp')
    _, sp, _ = parse(sp_path)
    assert len(old) == len(pt), (table, len(old), len(pt))
    manual = {int(i): t for i, t in MANUAL.get(table, {}).items()}
    hole = [i for i in range(len(old))
            if real(old[i]['text']) and not real(pt[i]['text'])]
    translations, fontes = {}, {'v8': 0, 'manual': 0, 'pt_correspondente': 0}
    for i in hole:
        if i in manual:
            translations[i] = manual[i]; fontes['manual'] += 1
        elif table == 'DevilProfile' and i in PROFILE_COUNTERPART:
            c = PROFILE_COUNTERPART[i]
            assert old[i]['text'] == old[c]['text'], (i, c)
            translations[i] = pt[c]['text'].rstrip()
            fontes['pt_correspondente'] += 1
        else:
            # só reaproveita a v8 se o inglês da antiga é o da Sp014
            assert old[i]['text'] == sp[i]['text'], (table, i, old[i]['text'][:80])
            assert real(v8[i]['text']), (table, i)
            translations[i] = v8[i]['text'].strip(); fontes['v8'] += 1
    for i in REPURPOSED.get(table, set()):
        assert i in manual, (table, i)
        translations[i] = manual[i]; fontes['manual'] += 1
    # tags preservadas vs inglês da antiga
    for i, t in translations.items():
        assert re.findall(r'<[^>]+>', old[i]['text']) == \
            re.findall(r'<[^>]+>', t), (table, i)
    out_entries, slot, livre = [], [], []
    for i, e in enumerate(pt):
        if i in translations:
            prefix, field, modo = inject(e, translations[i])
            (slot if modo == 'slot' else livre).append(i)
            out_entries.append((prefix, e['hashfield'], field))
        else:
            out_entries.append((e['prefix'], e['hashfield'], e['textfield']))
    data = assemble(out_entries, pt_tail, len(pt))
    open(f'build/final-antiga/{table}.uexp', 'wb').write(data)
    off = patch_uasset(f'oficial-pt/{table}.uasset',
                       os.path.getsize(f'oficial-pt/{table}.uexp'),
                       f'build/final-antiga/{table}.uasset', len(data))
    register(table, pak_rel, data,
             {'entries': len(pt), 'buraco_antiga': len(hole),
              'injetados': len(translations), 'fontes': fontes,
              'slot_exato': len(slot), 'comprimento_livre': len(livre),
              'uasset_serialsize_offset': off})

# ---------- DevilRace: entradas 0-52 da v8 (sem Reaper) ----------
_, old_race, _ = parse('antiga-en/DevilRace.uexp')
_, v8_race, v8_race_tail = parse('build/final-v8/DevilRace.uexp')
assert len(old_race) == 53 and len(v8_race) == 54
assert [e['text'].strip() for e in old_race] == \
    ['Godly', 'Tenma'] + [e['text'].strip() for e in old_race[2:]]
out_entries = [(e['prefix'], e['hashfield'], e['textfield'])
               for e in v8_race[:53]]
data = assemble(out_entries, v8_race_tail, 53)
open('build/final-antiga/DevilRace.uexp', 'wb').write(data)
off = patch_uasset('build/final-v8/DevilRace.uasset',
                   os.path.getsize('build/final-v8/DevilRace.uexp'),
                   'build/final-antiga/DevilRace.uasset', len(data))
register('DevilRace', r'Common\DevilRace', data,
         {'entries': 53, 'injetados': 6,
          'racas_novas': ['Sagrado', 'Tenma', 'Onmyo', 'Invocador',
                          'Renomado', 'Bruxa'],
          'sem_reaper': True, 'uasset_serialsize_offset': off})

# ---------- GardenSpeech: cópia da v8 ----------
for g in GARDEN:
    for ext in ('uexp', 'uasset'):
        shutil.copyfile(f'build/final-v8/GardenSpeech/{g}.{ext}',
                        f'build/final-antiga/GardenSpeech/{g}.{ext}')
    _, es, _ = parse(f'build/final-antiga/GardenSpeech/{g}.uexp',
                     validate_size=False)
    register(g, 'Garden\\SpeechType\\' + g,
             open(f'build/final-antiga/GardenSpeech/{g}.uexp', 'rb').read(),
             {'entries': len(es), 'injetados': 1, 'copia_v8': True})

# ---------------- Validações completas ----------------
CHECKS = [(t, f'antiga-en/{t}.uexp', f'oficial-pt/{t}.uexp')
          for t in TABLES] + \
         [('DevilRace', 'antiga-en/DevilRace.uexp', 'oficial-pt/DevilRace.uexp')] + \
         [(g, f'mod-en/GardenSpeech/{g}.uexp',
           f'oficial-pt/GardenSpeech/{g}.uexp') for g in GARDEN]

for table, old_path, pt_path in CHECKS:
    is_garden = table in GARDEN
    sub = 'GardenSpeech/' if is_garden else ''
    raw = open(f'build/final-antiga/{sub}{table}.uexp', 'rb').read()
    _, fin, _ = parse(f'build/final-antiga/{sub}{table}.uexp',
                      validate_size=not is_garden)
    _, old, _ = parse(old_path, validate_size=not is_garden)
    pt_raw, pt, _ = parse(pt_path, validate_size=not is_garden)
    if is_garden:
        assert struct.unpack_from('<i', fin[0]['prefix'],
                                  len(fin[0]['prefix']) - 31)[0] == \
            55 + fin[0]['payload'], table
    assert struct.unpack_from('<q', raw, 16)[0] == len(raw) - 49, table
    assert struct.unpack_from('<q', raw, 53)[0] == len(raw) - 102, table
    expected_count = struct.unpack_from('<i', pt_raw, 33)[0] if is_garden \
        else len(fin)
    assert struct.unpack_from('<i', raw, 33)[0] == expected_count, table
    # zero buraco onde a antiga tem texto real
    lim = min(len(old), len(fin))
    buracos = [i for i in range(lim)
               if real(old[i]['text']) and not real(fin[i]['text'])]
    if table == 'GardenSpeechMsg_008_Girl':
        buracos = [i for i in buracos if i != 80]
    assert not buracos, (table, buracos[:10])
    # nativos pt byte a byte (exceto reaproveitados e DevilRace anexada)
    if table == 'DevilRace':
        nat_diff = [i for i in range(len(pt)) if real(pt[i]['text'])
                    and (fin[i]['textfield'] != pt[i]['textfield']
                         or fin[i]['hashfield'] != pt[i]['hashfield'])]
    else:
        nat_diff = [i for i in range(len(pt)) if real(pt[i]['text'])
                    and i not in REPURPOSED.get(table, set())
                    and (fin[i]['textfield'] != pt[i]['textfield']
                         or fin[i]['hashfield'] != pt[i]['hashfield'])]
    assert not nat_diff, (table, nat_diff[:10])
    # SerialSize + FNames dentro do name map
    u = open(f'build/final-antiga/{sub}{table}.uasset', 'rb').read()
    assert struct.pack('<q', len(raw) - 4) in u, table
    names = name_map(f'build/final-antiga/{sub}{table}.uasset')
    fnames = TagParser(raw, names).run()
    bad = [(pos, idx, num, kind) for pos, idx, num, kind in fnames
           if not 0 <= idx < len(names)]
    assert not bad, (table, bad[:10])
    report['tabelas'][table].update(
        {'name_map': len(names), 'fnames': len(fnames),
         'fnames_fora_do_mapa': 0, 'buracos': 0, 'validado': True})
    print(table, 'validado:', len(fin), 'entradas,', len(fnames),
          'FNames no mapa de', len(names), ', buracos 0')

# conferências pontuais do recorte
_, names_fin, _ = parse('build/final-antiga/CharacterName.uexp')
assert names_fin[420]['text'].strip() == 'Yu Narukami'
assert names_fin[545]['text'].strip() == 'Gorgon'
assert not real(names_fin[1046]['text'])  # Holawaka não existe na antiga
_, prof_fin, _ = parse('build/final-antiga/DevilProfile.uexp')
assert not [i for i, e in enumerate(prof_fin)
            if 'Efeito em Cadeia' in e['text'] or 'Chain Effect' in e['text']]
_, item_fin, _ = parse('build/final-antiga/ItemName.uexp')
assert item_fin[414]['text'].strip() == 'Essência de Dante'
assert item_fin[416]['text'].strip() == 'Essência de Tiamat'
assert item_fin[615]['text'].strip() == 'Essência de Helel'
assert not real(item_fin[114]['text'])  # Sudarshana não existe na antiga
_, race_fin, _ = parse('build/final-antiga/DevilRace.uexp')
assert len(race_fin) == 53 and race_fin[52]['text'].strip() == 'Bruxa'
_, skill_fin, _ = parse('build/final-antiga/SkillName.uexp')
assert len(skill_fin) == 950
print('recortes conferidos: Yu/Gorgon, sem Chain Effect, essências da '
      'antiga, DevilRace 53 sem Reaper, SkillName 950')

report['arquivos'] = {}
for root, _, files in os.walk('build/final-antiga'):
    for f in sorted(files):
        if f == 'build-info-antiga.json':
            continue
        p = os.path.join(root, f)
        relp = os.path.relpath(p, 'build/final-antiga')
        report['arquivos'][relp] = {
            'size': os.path.getsize(p),
            'md5': hashlib.md5(open(p, 'rb').read()).hexdigest()}
        print(relp, report['arquivos'][relp]['size'],
              report['arquivos'][relp]['md5'])
assert len(report['arquivos']) == 40, len(report['arquivos'])
json.dump(report, open('build/final-antiga/build-info-antiga.json', 'w'),
          ensure_ascii=False, indent=1)
print('build/final-antiga pronta e validada: 20 tabelas, 40 arquivos')
