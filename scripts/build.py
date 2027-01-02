#!/usr/bin/env python3
"""Gera as tabelas da tradução pt-BR a partir das fontes do repo.

Uso:
    python scripts/build.py            # Sp014 (v12) + versão antiga (antiga-v3)
    python scripts/build.py sp014      # só a versão atual do mod (Sp014)
    python scripts/build.py antiga     # só a versão antiga do mod

Pré-requisitos (arquivos de terceiros, não versionados — extraia da sua
própria instalação e coloque na raiz do repo):
    oficial-pt/   tabelas oficiais pt do jogo base (exportadas via FModel)
    mod-en/       tabelas em inglês do mod Sp014
    antiga-en/    tabelas em inglês da versão antiga (só p/ `antiga`)
    mod-fusao/    UniteCombineTable.uexp/.uasset, UniteTable.uexp e
                  NKMBaseTable.uexp do pak do mod Sp014 (só p/ v12)

A geração é uma cadeia: cada etapa parte das tabelas da anterior e
valida a própria saída. As tabelas finais ficam em build/final-v12/
(21 tabelas de texto + UniteCombineTable, Sp014) e build/final-antiga-v3/ (20 tabelas, antiga).
"""
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(BASE, "scripts")

# Cadeia da Sp014: v3 mescla sobre o pt oficial; v4 fecha o buraco de
# nomes/skills/perfis; v5 adiciona raças e itens; v6 traduz o restante;
# v7 corrige os FName das entradas anexadas; v8 aplica as correções de
# lore da auditoria; v9/v10 corrigem a quebra de linha dos perfis;
# v11 expande os perfis dos protagonistas de outros jogos;
# v12 libera a fusão normal dos demônios do mod (UniteCombineTable).
CADEIA_SP014 = [f"build_final_v{n}.py" for n in range(3, 13)]
# A antiga reaproveita a v8 com recortes; depois v9/v10 aplicam nela a
# mesma correção de overflow dos perfis.
CADEIA_ANTIGA = ["build_final_antiga.py", "build_final_v9.py",
                 "build_final_v10.py"]


def rodar(scripts):
    for script in scripts:
        print(f"== {script}", flush=True)
        subprocess.run([sys.executable, os.path.join(SCRIPTS, script)],
                       cwd=BASE, check=True)


def main():
    alvo = sys.argv[1] if len(sys.argv) > 1 else "tudo"
    if alvo == "sp014":
        rodar(CADEIA_SP014)
    elif alvo == "antiga":
        # build_final_antiga.py parte da final-v8; garante a cadeia até ela.
        if not os.path.isdir(os.path.join(BASE, "build", "final-v8")):
            rodar(CADEIA_SP014[:6])  # v3..v8
        rodar(CADEIA_ANTIGA)
    elif alvo == "tudo":
        rodar(CADEIA_SP014[:6])          # v3..v8
        rodar(["build_final_antiga.py"])  # antiga parte da v8
        rodar(CADEIA_SP014[6:9])         # v9/v10 nas duas builds
        rodar(CADEIA_SP014[9:])          # v11/v12 só na Sp014
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
