#!/usr/bin/env python3
"""Gera build/final-v12/ a partir da v11: tradução pt-BR (21 tabelas,
byte a byte como a v11) + UniteCombineTable nova que libera a fusão
normal dos demônios do mod como ingrediente.

Contexto (investigação de 2027-01-01): o jogo não calcula fusão na
hora; consulta a UniteCombineTable, lista pré-computada de pares
{Key, Id1, Id2, ResultId} (54.909 pares na Sp014). 144 dos 278
demônios usáveis do mod nunca aparecem como ingrediente, então não
têm match na fusão diádica: a maioria foi cadastrada pelo autor do
mod só como fusão especial de receita única. A v12 vai além de
tradução: é uma mudança de equilíbrio nossa, preservando TODOS os
pares existentes (receitas especiais intactas) e anexando pares
novos pela regra normal do próprio jogo.

Regra normal deduzida dos arquivos e validada: raça-resultado pela
tabela de raças da UniteTable (seção 1, 609 linhas) e demônio =
menor nível da raça-resultado >= teto(média dos níveis) + 1, dentro
do pool de demônios do jogo base que já são resultado de fusão
normal (201 demônios; especiais/DLC/história ficam fora, como no
jogo base, e demônio do mod não vira resultado normal — a receita
especial dele continua sendo o caminho para obtê-lo). Essa regra
reproduz 28.494/28.494 pares base+base existentes. Mesma raça ->
Elemento da seção 2 da UniteTable; demônio + Elemento -> sobe/desce
um degrau na raça (seção 3), como no jogo base.

Raças sem linha na tabela de raças usam uma raça-proxy, ou seja, as
linhas da proxy valem para ela (decisão nossa, documentada):
- Godly (0) -> Deity: raça de deuses criadores, quase sempre só de
  chefe (SMT II, Strange Journey Redux, SMT IV); na classificação da
  franquia fica na espécie Gods ao lado de Deity/Megami.
- Onmyo (9) -> Genma: sem equivalente jogável histórico; Genma é a
  raça de figuras lendárias humanas/sagradas do SMT V.
- Meta (39), Human (47), Summoner (50) -> Genma: na franquia são
  raças da espécie Humans (protagonistas e invocadores); Genma é o
  equivalente jogável mais próximo no SMT V.
- Nahobino (40) -> Deity e Panagia (43) -> Megami: no jogo base os
  pares de Tao/Yoko/Tsukuyomi são explicitamente sem fusão
  (ResultId=0); liberar os equivalentes do mod é desvio consciente,
  para cumprir o objetivo de liberar todos os usáveis.
- Famed (51) -> Wargod: no SMT IV/Apocalypse, Famed só sai por
  fusão especial/acidente e deriva das raças Hero/General; e é o
  proxy que o próprio autor do mod usou nos pares que ele gerou
  (Guan Yu/Rama/Hagen: raça-resultado bate com Wargod em ~98%).
- Witch (52) -> Femme: em Devil Summoner/Soul Hackers as bruxas
  (Jahi, Leanan Sidhe...) ficam no grupo Femme.
- Reaper (53) -> Femme: Reaper é raça normal em Strange Journey e
  SMT IV/Apocalypse (com linha própria lá); no SMT V não há linha,
  e o proxy que o autor usou para a Hel foi Femme (58/59 pares).
Fontes: Megami Tensei Wiki (páginas Famed, Godly, Reaper) e a
tabela de fusão do SMT IV Apocalypse (aqiu384.github.io).

Formato: os pares novos são ANEXADOS ao fim da m_Data, sem tocar
nos existentes, que é o que o autor do mod fez (TableMax=48149 é a
contagem do jogo base e ele anexou 6.760 pares além dela sem
atualizar o campo; mantemos TableMax como está). Atualizamos a
contagem do array, o Size da m_Data e o SerialSize do .uasset
(= tamanho do .uexp - 4). Key = min(Id1,Id2)<<16 | max(Id1,Id2),
Id1 < Id2 nos pares novos.

Pré-requisitos além dos da tradução (arquivos do mod, não
versionados — extraia do pak do mod Sp014 para a raiz do repo):
    mod-fusao/UniteCombineTable.uexp
    mod-fusao/UniteCombineTable.uasset
    mod-fusao/UniteTable.uexp
    mod-fusao/NKMBaseTable.uexp
E os nomes: oficial-pt/CharacterName.uexp (para saber quais slots
são do mod: NOT USED no pt oficial) e build/final-v11/
CharacterName.uexp (nome real no mod, já traduzido).
"""
import collections
import json
import math
import os
import re
import shutil
import struct

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE)

SRC = "build/final-v11"
DST = "build/final-v12"
FUSAO = "mod-fusao"

# raça sem linha na tabela -> raça-proxy (ver docstring)
PROXY = {0: 10, 9: 14, 39: 14, 40: 10, 43: 3, 47: 14, 50: 14,
         51: 11, 52: 28, 53: 28}
ELEMENTOS = (155, 156, 157, 158)

NAMES_UASSET = [
    "/Game/Blueprints/Gamedata/BinTable/Unite/UniteCombineTable",
    "/Script/CoreUObject", "/Script/Project", "ArrayProperty",
    "Class", "Default__UniteTableAsset", "Id1", "Id2",
    "IntProperty", "Key", "m_Data", "m_Head", "None", "Package",
    "ResultId", "StructProperty", "TableMax", "UniteCombineData",
    "UniteCombineHead", "UniteCombineTable", "UniteTableAsset", "",
]
EXTRA = {"EnumProperty": 8, "ArrayProperty": 8, "StructProperty": 24,
         "BoolProperty": 1, "MapProperty": 16, "SetProperty": 8}
PAT = re.compile(rb"\x21\x00\x00\x00([0-9A-F]{32})\x00")


def parse_msg(path):
    d = open(path, "rb").read()
    out = []
    for m in PAT.finditer(d):
        lf = struct.unpack_from("<i", d, m.end())[0]
        payload = abs(lf) * (2 if lf < 0 else 1)
        raw = d[m.end() + 4:m.end() + 4 + payload
                - (2 if lf < 0 else 1)]
        out.append(raw.decode("utf-16-le" if lf < 0 else "ascii",
                               "replace"))
    return out


def parse_tbcr(path):
    d = open(path, "rb").read()
    tb = d.find(b"TBCR")
    hdr, nsec = struct.unpack_from("<2i", d, tb + 4)
    secs = []
    for i in range(nsec):
        o = struct.unpack_from("<i", d, tb + 12 + 4 * i)[0]
        t = tb + hdr + o
        assert d[t:t + 4] == b"TBL1", path
        size, rec, _ = struct.unpack_from("<3i", d, t + 4)
        secs.append((t + 16, rec, size // rec if rec else 0))
    return d, secs


def parse_tags(d, pos, end):
    out = []
    while pos < end:
        name, num = struct.unpack_from("<2i", d, pos)
        if name == 12 and num == 0:  # None
            return out, pos + 8
        name, num, typ, tnum, size, arr = struct.unpack_from(
            "<6i", d, pos)
        ex = EXTRA.get(NAMES_UASSET[typ], 0)
        hg = d[pos + 24 + ex]
        vs = pos + 24 + ex + 1 + (16 if hg else 0)
        out.append((NAMES_UASSET[name], size, vs, pos))
        pos = vs + size
    return out, pos


def parse_combine(path):
    d = open(path, "rb").read()
    tags, _ = parse_tags(d, 0, len(d))
    assert [t[0] for t in tags] == ["m_Head", "m_Data"], tags
    head_sub, _ = parse_tags(d, tags[0][2], tags[0][2] + tags[0][1])
    table_max = struct.unpack_from("<i", d, head_sub[0][2])[0]
    _, size, vs, tag_pos = tags[1]
    cnt = struct.unpack_from("<i", d, vs)[0]
    # tag da struct interna: 49 bytes; entradas começam depois dela
    pos = vs + 4 + 49
    entries = []
    for _ in range(cnt):
        sub, pos2 = parse_tags(d, pos, len(d))
        entries.append({n: struct.unpack_from("<i", d, v)[0]
                        for n, s, v, p in sub})
        pos = pos2
    assert pos == vs + size, (pos, vs + size)
    return d, table_max, entries, tag_pos, vs


def main():
    for f in ("UniteCombineTable.uexp", "UniteCombineTable.uasset",
              "UniteTable.uexp", "NKMBaseTable.uexp"):
        if not os.path.exists(os.path.join(FUSAO, f)):
            raise SystemExit(
                f"falta {FUSAO}/{f} — extraia do pak do mod Sp014 "
                "(ver docstring deste script)")

    # --- demônios: raça, nível, usável, é do mod?
    nomes_mod = parse_msg(f"{SRC}/CharacterName.uexp")
    nomes_pt = parse_msg("oficial-pt/CharacterName.uexp")
    d_nkm, secs = parse_tbcr(f"{FUSAO}/NKMBaseTable.uexp")
    off0, rec, n_reg = secs[0]
    info = {}
    for i in range(n_reg):
        r = d_nkm[off0 + i * rec:off0 + (i + 1) * rec]
        info[i] = {
            "nome": nomes_mod[i] if i < len(nomes_mod) else "?",
            "raca": r[8],
            "nivel": struct.unpack_from("<i", r, 20)[0],
            "usavel": r[24] == 1 and "NOT USED" not in nomes_mod[i],
            "mod": i < len(nomes_pt) and "NOT USED" in nomes_pt[i]
                   and "NOT USED" not in nomes_mod[i],
        }
    mod_usaveis = [i for i in info if info[i]["mod"]
                   and info[i]["usavel"]]
    base_usaveis = [i for i in info if not info[i]["mod"]
                    and info[i]["usavel"]]
    assert len(mod_usaveis) == 278, len(mod_usaveis)

    # --- tabela de raças + mesma raça + elemento (UniteTable)
    d_uni, usecs = parse_tbcr(f"{FUSAO}/UniteTable.uexp")
    o, r, c = usecs[1]
    chart = {}
    for i in range(c):
        a, b, res, _ = d_uni[o + i * r:o + (i + 1) * r]
        chart[(a, b)] = res
        chart[(b, a)] = res
    o, r, c = usecs[2]
    mesma_raca = {d_uni[o + i * r]:
                  struct.unpack_from("<h", d_uni, o + i * r + 2)[0]
                  for i in range(c)}
    o, r, c = usecs[3]
    elem_dir = {}
    for i in range(c):
        elem_dir[(d_uni[o + i * r],
                  struct.unpack_from("<h", d_uni, o + i * r + 1)[0])] \
            = d_uni[o + i * r + 3]  # 1 = sobe, 3 = desce

    # --- pares existentes
    raw, table_max, entries, tag_pos, vs = parse_combine(
        f"{FUSAO}/UniteCombineTable.uexp")
    existentes = {(min(x["Id1"], x["Id2"]), max(x["Id1"], x["Id2"]))
                  for x in entries}
    grau = collections.Counter()
    for x in entries:
        grau[x["Id1"]] += 1
        grau[x["Id2"]] += 1
    ingrediente_antes = {i for i in mod_usaveis if grau[i] > 0}

    # --- pool de resultados normais: base que já é resultado de
    # fusão normal (raça-resultado bate com a tabela, raças distintas)
    chart_res = collections.Counter()
    for x in entries:
        a, b, res = x["Id1"], x["Id2"], x.get("ResultId", 0)
        if res and info[a]["raca"] != info[b]["raca"] and \
                chart.get((info[a]["raca"], info[b]["raca"])) \
                == info[res]["raca"]:
            chart_res[res] += 1
    pool = [i for i in base_usaveis if chart_res[i] > 0]
    por_raca = collections.defaultdict(list)
    for i in pool:
        por_raca[info[i]["raca"]].append(i)
    for raca in por_raca:
        por_raca[raca].sort(key=lambda i: (info[i]["nivel"], i))

    # validação da regra: reproduz os pares base+base existentes
    ok = tot = 0
    for x in entries:
        a, b, res = x["Id1"], x["Id2"], x.get("ResultId", 0)
        if not res or res not in pool or info[a]["mod"] \
                or info[b]["mod"] or info[a]["raca"] == info[b]["raca"]:
            continue
        cr = chart.get((info[a]["raca"], info[b]["raca"]))
        if cr is None or info[res]["raca"] != cr:
            continue
        tot += 1
        if resultado_normal(a, b, chart, por_raca, info) == res:
            ok += 1
    assert tot and ok == tot, (ok, tot)

    # --- gerar pares novos: pelo menos um ingrediente do mod,
    # parceiro usável que já funde (base com grau alto ou mod),
    # par ainda não existente (par existente, mesmo ResultId=0,
    # é preservado como está)
    parceiros = [i for i in base_usaveis if grau[i] >= 50] \
        + mod_usaveis
    novos = []
    for a in mod_usaveis:
        for b in parceiros:
            if b <= a:
                continue
            if (a, b) in existentes:
                continue
            res = resultado_par(a, b, chart, mesma_raca, elem_dir,
                                por_raca, info)
            if res:
                novos.append((a, b, res))
    novos.sort()
    grau_depois = grau + collections.Counter(
        i for par in novos for i in par[:2])
    ingrediente_depois = {i for i in mod_usaveis
                          if grau_depois[i] > 0}
    fora = [info[i]["nome"] for i in mod_usaveis
            if i not in ingrediente_depois]

    # --- montar o .uexp novo: anexar entradas ao fim da m_Data
    # modelo de entrada: copia os bytes de uma entrada existente com
    # os 4 campos e troca os valores (tags/FNames idênticos)
    modelo = None
    pos = vs + 4 + 49
    for x in entries:
        sub, pos2 = parse_tags(raw, pos, len(raw))
        if len(sub) == 4:
            modelo = (raw[pos:pos2],
                      {n: v - pos for n, s, v, p in sub})
            break
        pos = pos2
    assert modelo
    tpl, offsets = modelo
    corpo = bytearray()
    for a, b, res in novos:
        ent = bytearray(tpl)
        for nome, valor in (("Id1", a), ("Id2", b),
                            ("Key", (a << 16) | b),
                            ("ResultId", res)):
            struct.pack_into("<i", ent, offsets[nome], valor)
        corpo += ent
    # m_Data: Size no tag (offset tag_pos+16) e contagem em vs;
    # o restante do arquivo (cabeçalho + entradas + rodapé) é o
    # original byte a byte, com o corpo novo inserido no fim do array
    tags, _ = parse_tags(raw, 0, len(raw))
    _, size, vs2, tag_pos2 = tags[1]
    fim_array = vs2 + size
    novo = bytearray(raw[:fim_array] + corpo + raw[fim_array:])
    struct.pack_into("<i", novo, tag_pos2 + 16, size + len(corpo))
    struct.pack_into("<i", novo, vs2, len(entries) + len(novos))

    # .uasset: só o SerialSize muda (= .uexp - 4)
    uasset = bytearray(open(f"{FUSAO}/UniteCombineTable.uasset",
                            "rb").read())
    serial_antigo = len(raw) - 4
    achados = [i for i in range(len(uasset) - 3)
               if struct.unpack_from("<i", uasset, i)[0]
               == serial_antigo]
    assert len(achados) == 1, achados
    struct.pack_into("<i", uasset, achados[0], len(novo) - 4)

    # --- saída: cópia da v11 + tabela de fusão
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST)
    open(f"{DST}/UniteCombineTable.uexp", "wb").write(novo)
    open(f"{DST}/UniteCombineTable.uasset", "wb").write(uasset)

    # --- validação final: relê a tabela gerada
    _, tm2, entries2, _, _ = parse_combine(
        f"{DST}/UniteCombineTable.uexp")
    assert tm2 == table_max
    assert len(entries2) == len(entries) + len(novos)
    assert entries2[:len(entries)] == entries  # existentes intactos
    for (a, b, res), x in zip(novos, entries2[len(entries):]):
        assert (x["Id1"], x["Id2"], x["ResultId"]) == (a, b, res)
        assert x["Key"] == (a << 16) | b and a < b

    info_out = {
        "base": SRC,
        "pares_antes": len(entries),
        "pares_novos": len(novos),
        "pares_depois": len(entries2),
        "table_max_mantido": table_max,
        "regra_validada_base_base": f"{ok}/{tot}",
        "pool_resultados_normais": len(pool),
        "mod_usaveis": len(mod_usaveis),
        "mod_ingrediente_antes": len(ingrediente_antes),
        "mod_ingrediente_depois": len(ingrediente_depois),
        "mod_fora": fora,
        "proxy_racas": {str(k): v for k, v in PROXY.items()},
        "size_uexp": len(novo),
    }
    with open(f"{DST}/build-info-v12.json", "w",
              encoding="utf-8") as f:
        json.dump(info_out, f, ensure_ascii=False, indent=1)
    print(json.dumps(info_out, ensure_ascii=False, indent=1))


def raca_efetiva(i, info):
    return PROXY.get(info[i]["raca"], info[i]["raca"])


def resultado_normal(a, b, chart, por_raca, info):
    cr = chart.get((raca_efetiva(a, info), raca_efetiva(b, info)))
    if cr is None or cr not in por_raca:
        return None
    alvo = math.ceil((info[a]["nivel"] + info[b]["nivel"]) / 2) + 1
    cand = [i for i in por_raca[cr] if info[i]["nivel"] >= alvo]
    return cand[0] if cand else por_raca[cr][-1]


def resultado_par(a, b, chart, mesma_raca, elem_dir, por_raca, info):
    # demônio + Elemento: sobe/desce um degrau na raça do demônio
    if a in ELEMENTOS or b in ELEMENTOS:
        el, dem = (a, b) if a in ELEMENTOS else (b, a)
        raca = raca_efetiva(dem, info)
        direcao = elem_dir.get((raca, el))
        lst = por_raca.get(raca)
        if direcao is None or not lst:
            return None
        if direcao == 1:  # sobe: menor nível acima do demônio
            acima = [i for i in lst
                     if info[i]["nivel"] > info[dem]["nivel"]]
            return acima[0] if acima else lst[0]
        abaixo = [i for i in lst
                  if info[i]["nivel"] < info[dem]["nivel"]]
        return abaixo[-1] if abaixo else lst[-1]
    if raca_efetiva(a, info) == raca_efetiva(b, info):
        return mesma_raca.get(raca_efetiva(a, info))
    return resultado_normal(a, b, chart, por_raca, info)


if __name__ == "__main__":
    main()
