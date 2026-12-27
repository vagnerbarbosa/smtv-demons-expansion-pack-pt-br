# SMT5V — Demon and Skill Expansion em pt-BR

Tradução para português brasileiro do mod **Demon and Skill Expansion** de
*Shin Megami Tensei V: Vengeance* (SMT5V).

A tradução é um pak "filho" (`zzDemonExpansion.pt-br_P.pak`, poucos MB) que
carrega **depois** do pak original do mod (o "pai", ~3,2 GB, intocado) e
sobrescreve só as tabelas de texto. O jogo carrega a pasta de idioma
`L10N\pt` (não `pt-BR`).

## Estado atual — v3 mesclada, validada em jogo (2026-12-27)

A base das tabelas é a **oficial pt do jogo** (extraída via FModel); só o
conteúdo novo do mod é injetado traduzido. Demônios e skills nativos ficam
em português oficial (ex.: Grã-Pixie, com nome e história certos).

- **66 perfis** traduzidos na tabela `DevilProfile`, com acentos completos:
  os demônios novos do mod (Ares, Vesta, Sekhmet, Dullahan, Mammon,
  Melusine, Trish etc.) + os perfis com a mecânica nova **Chain Effect**.
- **70 nomes de skills** traduzidos na tabela `SkillName`. Os outros 8
  (skills Qadištu) já tinham nome oficial pt para a mesma skill
  (ex.: "Mandato das Qadištu") e foram mantidos no oficial.
- **16 nomes de demônios novos** injetados na `CharacterName`, sem mexer
  nos nomes nativos.
- **Comprimento livre validado:** textos que não cabem no slot original
  são gravados completos, atualizando o campo `Size` da entrada
  (`offset_hash-31` = 55 + payload). Era esse campo desatualizado que
  causava "Corrupt data found"/crash nas tentativas anteriores.
- A `SkillName` oficial pt tem 950 entradas contra 2000 do mod; as
  entradas 950–1999 são anexadas da tabela do mod (com os nomes
  traduzidos onde aplicável) e a contagem no cabeçalho (int32, offset 33)
  é atualizada. Validado em jogo junto com o restante da v3.

## Como empacotar

1. Gere as tabelas finais com `build_final_v3.py`. Ele precisa, localmente:
   as tabelas oficiais pt em `oficial-pt/` (exportadas via FModel do jogo
   base) e as tabelas em inglês do mod — nenhuma delas está neste
   repositório, por serem binários de terceiros.
2. Monte a estrutura `Project\Content\L10N\pt\Blueprints\Gamedata\BinTable\...`
   com as tabelas geradas (`DevilProfile`, `SkillName`, `CharacterName`,
   `.uexp` + `.uasset`).
3. Empacote com o UnrealPak (comando em `comando-teste.txt`), gerando
   `zzDemonExpansion.pt-br_P.pak` direto na pasta
   `SMT5V\Project\Content\Paks\~mods`, ao lado do `Demon Expansion.pak`.
   O prefixo `zz` e o sufixo `_P` garantem o carregamento depois do pai.
   Sem o pak pai presente, o filho sozinho não funciona.

## Trade-offs restantes

- Só três tabelas estão traduzidas/mescladas (`DevilProfile`, `SkillName`,
  `CharacterName`). Outras tabelas do mod (descrições de skills, itens,
  missões etc.) seguem como o mod as entrega.
- **88 skills duvidosas** (`skills-duvidosas.json`, índices 1080–1179)
  não foram traduzidas: mistura de skills únicas do jogo base com
  possíveis skills novas do mod. A lista oficial pt resolve parte da
  dúvida, mas a revisão dessas entradas ainda não foi feita.
- Atualizações do mod podem quebrar a mescla (índices/entradas novas) e
  exigir regerar as tabelas.

## Estrutura do repositório

- `FORMATO-E-REINJECAO.md` — formato das tabelas BinTable, causa raiz dos
  erros, técnicas v2 (slot exato) e v3 (mescla + comprimento livre) e
  resultados dos testes em jogo.
- `extraido/` — textos extraídos das tabelas em inglês do mod (JSON).
- `traducao-lote1.json`, `traducao-lote2.json` — traduções.
- `skills-duvidosas.json` — skills aguardando identificação/revisão.
- `build_final_v2.py` — gerador da v2 (slot exato sobre as tabelas
  inglesas; passou em jogo, mas textos nativos voltavam ao inglês).
- `build_final_v3.py` — gerador da v3 atual (mescla sobre o oficial pt).
- `final-v3/build-info-v3.json` — metadados da geração v3 (entradas em
  slot exato vs. comprimento livre por tabela). As tabelas binárias
  geradas (`.uexp`/`.uasset`) não são versionadas: são derivadas de
  binários de terceiros e reproduzíveis com o script.
- `comando-teste.txt` — comando de empacotamento com o UnrealPak.
