#!/usr/bin/env python3
"""Gera final-v2 sem deslocar offsets nem alterar placeholders.

Diagnóstico 2026-12-27: antes de cada entrada há uma FPropertyTag
ArrayProperty cujo Size (int32 em offset_hash-31) é
14 + 37 (campo hash) + 4 + payload do texto. Alterar o comprimento em
bytes do texto sem atualizar esse Size dessincroniza o parser
(corrupt data / crash), mesmo com tamanho total do arquivo igual.

Técnica v2: cada tradução ocupa EXATAMENTE o slot em bytes da string
original (mesmo payload), com padding de espaços dentro da própria
string. Slots originalmente ANSI recebem português sem acento (ASCII,
orçamento = caracteres originais); slots originalmente UTF-16 mantêm
acentos (orçamento = caracteres originais). Nenhum outro byte muda:
hashes, tags (incl. Size por entrada), structs e placeholders intactos.
"""
import json, os, struct, unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
os.makedirs('final-v2', exist_ok=True)

def parse_texts(path, entries):
    d = open(path, 'rb').read(); pos = entries[0]['offset_hash']; out = []
    for i, e in enumerate(entries):
        pos += 37
        lf = struct.unpack_from('<i', d, pos)[0]; pos += 4
        if lf > 0:
            t = d[pos:pos + lf - 1].decode(); pos += lf
        else:
            t = d[pos:pos + (-lf - 1) * 2].decode('utf-16-le'); pos += (-lf) * 2
        bl = abs(e['len_field']) * (2 if e['len_field'] < 0 else 1)
        pos += (entries[i + 1]['offset_hash'] if i + 1 < len(entries)
                else len(d)) - (e['offset_text'] + bl)
        out.append(t)
    return out

def strip_accents(s):
    s = ''.join(c for c in unicodedata.normalize('NFKD', s)
                if not unicodedata.combining(c))
    return (s.replace('\u2018', "'").replace('\u2019', "'")
             .replace('\u201c', '"').replace('\u201d', '"')
             .replace('\u2013', '-').replace('\u2014', '-'))

# Encurtamentos manuais de perfis que estouravam o slot (índice: texto novo)
PROFILE_SHORT = {
    24: None, 1121: None,  # preenchidos abaixo (mesmo texto)
    1119: "O deus da guerra grego.\n\nOs outros deuses o odiavam por sua\nnatureza cruel e violenta. Ele se\nopunha a Atena, deusa da guerra\nestrategica.",
    1126: "Uma fada fantasmagorica do folclore\nirlandes.\n\nAvista-la e pressagio de morte. Ela\nconduz a carruagem Coiste Bodhar,\npuxada por cavalos sem cabeca, e para\ndiante dos destinados a morrer logo.\nA propria Dullahan nao tem cabeca e\na carrega sob um braco. Retratada\ncomo cavaleiro sem cabeca, na lenda\noriginal ela e mulher.",
    1128: "Mammon e um demonio de alta patente\nno Inferno.\n\nUm dos sete principes do inferno,\ncada um representando um Pecado\nCapital; Mammon representa a\nGanancia. Escritos posteriores, como\no Dictionnaire Infernal de De Plancy,\no fazem embaixador do inferno na\nInglaterra. Para Carlyle, em Past and\nPresent, o \"Evangelho do Mammonismo\"\nera personificacao metaforica do\nespirito materialista do seculo XIX.",
    1129: "Melusine, ou Melusina, e um espirito\nfeminino das aguas doces no folclore\neuropeu medieval.\n\nE encontrada em fontes e rios\nsagrados. Geralmente retratada como\nmulher serpente ou peixe da cintura\npara baixo, semelhante a uma sereia,\nmas as vezes ilustrada com asas,\nduas caudas, ou ambos.",
    1132: "Espiritos do folclore Pueblo dos\nnativos americanos.\n\nSeu nome significa \"povo das nuvens\".\nDizem que humanos se tornam povo das\nnuvens ao morrer, e que vivem em\nmontanhas abaixo de lagos e oceanos.",
    1133: None,  # ajuste pontual abaixo
}
_sarasvati = ("Efeito em Cadeia:\nEcos da Pureza:\nQuando um membro do grupo (incl. o\n"
              "usuario) realiza um ataque de Gelo,\ncausa dano de Gelo (Poder: 50) a um\n"
              "unico inimigo.\n\nConsorte de Brahma na mitologia\nhindu. Personifica o rio; "
              "seu nome\nsignifica \"aquela que flui\". Deusa da\nmusica e da arte, "
              "habilidosa em toda\natividade artistica ou criativa.")
PROFILE_SHORT[24] = _sarasvati
PROFILE_SHORT[1121] = _sarasvati

# Nomes de skills encurtados para caber no slot (nome EN: nome v2)
SKILL_SHORT = {
    'Lord of the Dead': 'Senhor Mortos',
    "Call of R\u2018lyeh": "Voz de R'lyeh",
    'Qadi\u0161tu Artifice': 'Arte Qadi\u0161tu',
    'Qadi\u0161tu Savagery': 'F\u00faria Qadi\u0161tu',
    'Divine Proxy': 'Proxy Divino',
    'Qadi\u0161tu Entropy': 'Caos Qadi\u0161tu',
    'Sinister Malice': 'Malicia Negra',
    'Abyssal Shackles': 'Grilhoes Abismo',
    '5.67 Billion Hands': 'Maos de 5,67 Bi',
    'Dark Eclipse Voltage': 'Voltagem do Eclipse',
    'Shimmer Arrow': 'Flecha Brilho',
    'Resonant Shadow Strike': 'Golpe Sombrio Ecoante',
    'Vow of Obedience': 'Voto Obediencia',
    'Best Friends': 'Amigos Fieis',
    'Decree of Vaisravana': 'Decreto Vaisravana',
    'Wearer of Darkness': 'Veste das Trevas',
    "Golden Age's Ruler": 'Regente Era Aurea',
    'Realm of Asuras': 'Reino Asuras',
    'Trial of Hate': 'Prova do Odio',
    'Dragonblood Champion': 'Campeao Draconico',
    'Lord of Flames': 'Senhor Chamas',
    'Demon-Hunting Blade': 'Lamina Caca-Demonio',
    'Judgment of Rta': 'Juizo de Rta',
    'Passionate Allure': 'Atracao Ardente',
    'Passionate Rage': 'Furia Ardente',
    'Banquet of the Fly Lord': 'Banquete das Moscas',
    'Covenant Bless': 'Bencao Alianca',
    'Demoness of Joy': 'Demonia Alegria',
    'Bloody Feast': 'Festim Rubro',
    "Shaddai's Eye": 'Olho Shaddai',
    'Cursing Surge': 'Surto Maldito',
    'Solemnity': 'Gravidade',
    'Rebirth': 'Renovo',
    'Glacial Bloom': 'Flor Glacial',
    'Loyalty': 'Fiel',
}

info = json.load(open('final/build-info.json'))
report = {}

for table in ['DevilProfile', 'SkillName']:
    entries = json.load(open(f'extraido/{table}.json'))
    orig = bytearray(open(f'{table}.uexp', 'rb').read())
    final_texts = parse_texts(f'final/{table}.uexp', entries)
    out = bytearray(orig)
    applied = {}
    for i in info[table]['translated']:
        e = entries[i]
        payload = abs(e['len_field']) * (2 if e['len_field'] < 0 else 1)
        if table == 'DevilProfile' and i in PROFILE_SHORT and PROFILE_SHORT[i]:
            text = PROFILE_SHORT[i]
        elif table == 'DevilProfile' and i == 1133:
            text = strip_accents(final_texts[i].rstrip()).replace(
                'deus abrigado em muitos santuarios\nInari por todo o Japao e Ukano Mitama.',
                'deus dos santuarios Inari do Japao\ne Ukano Mitama.')
        elif table == 'SkillName' and e['text'] in SKILL_SHORT:
            text = SKILL_SHORT[e['text']]
        else:
            text = final_texts[i].rstrip()
        if e['len_field'] > 0:
            text = strip_accents(text)
            budget = payload - 1
            assert all(ord(c) < 128 for c in text), (table, i, text)
            assert len(text) <= budget, (table, i, len(text), budget, text)
            padded = text + ' ' * (budget - len(text))
            field = struct.pack('<i', payload) + padded.encode('ascii') + b'\x00'
        else:
            budget = payload // 2 - 1
            assert len(text) <= budget, (table, i, len(text), budget, text)
            padded = text + ' ' * (budget - len(text))
            field = (struct.pack('<i', -(budget + 1))
                     + padded.encode('utf-16-le') + b'\x00\x00')
        assert len(field) == 4 + payload, (table, i)
        out[e['offset_len']:e['offset_len'] + 4 + payload] = field
        applied[i] = text
    assert len(out) == len(orig)
    # validação: diffs só dentro dos campos de texto traduzidos
    allowed = set()
    for i in applied:
        e = entries[i]
        payload = abs(e['len_field']) * (2 if e['len_field'] < 0 else 1)
        allowed.update(range(e['offset_len'], e['offset_len'] + 4 + payload))
    diffpos = [j for j in range(len(orig)) if orig[j] != out[j]]
    assert all(j in allowed for j in diffpos), [j for j in diffpos if j not in allowed][:10]
    # Size por entrada (offset_hash-31) intacto e coerente em todas
    for e in entries:
        payload = abs(e['len_field']) * (2 if e['len_field'] < 0 else 1)
        assert struct.unpack_from('<i', out, e['offset_hash'] - 31)[0] == 55 + payload
    # re-extração: offsets/textos
    gen = parse_texts_bytes = None
    open(f'final-v2/{table}.uexp', 'wb').write(bytes(out))
    gen_texts = parse_texts(f'final-v2/{table}.uexp', entries)
    for i, e in enumerate(entries):
        if i in applied:
            assert gen_texts[i].rstrip() == applied[i], (table, i)
        else:
            assert gen_texts[i] == e['text'], (table, i)
    report[table] = {'size': len(out), 'translated': len(applied),
                     'diff_bytes': len(diffpos)}
    json.dump({str(i): applied[i] for i in sorted(applied)},
              open(f'final-v2/{table}-textos-v2.json', 'w'),
              ensure_ascii=False, indent=1)
    print(table, 'OK', len(out), 'bytes;', len(applied),
          'traduzidos no slot; bytes alterados', len(diffpos))

# CharacterName idêntica à final (inglesa do mod) e .uasset da DevilProfile
open('final-v2/CharacterName.uexp', 'wb').write(open('final/CharacterName.uexp', 'rb').read())
open('final-v2/DevilProfile.uasset', 'wb').write(open('DevilProfile.uasset', 'rb').read())
json.dump(report, open('final-v2/build-info-v2.json', 'w'), indent=1)
print('final-v2 pronta:', report)
