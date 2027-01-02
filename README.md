# SMT5V — Demon and Skill Expansion em pt-BR

![Status](https://img.shields.io/badge/status-validado%20em%20jogo-brightgreen)
![Idioma](https://img.shields.io/badge/idioma-pt--BR-blue)
![Plataforma](https://img.shields.io/badge/plataforma-PC%20%2F%20Steam-lightgrey)

Tradução para **português brasileiro** do conteúdo novo do mod
**Demons expansion pack** (Demon and Skill Expansion), de **CC Sims**,
para *Shin Megami Tensei V: Vengeance* (SMT5V), na versão de PC
(Steam). Página do mod: https://gamebanana.com/mods/528162
(versão de referência desta tradução: **Sp014**).

> Projeto de fã, sem fins lucrativos e sem qualquer afiliação com a
> Atlus, a SEGA ou o autor do mod. Veja [Créditos e aviso legal](#créditos-e-aviso-legal).

## Motivação

O SMT5V já tem tradução oficial para pt-BR, mas o mod **não suporta
português** (japonês, inglês, chinês, coreano, francês, italiano,
alemão e espanhol): quem joga em português vê os demônios, perfis e
skills novos em inglês ou como placeholder.

Este projeto traduz **só o conteúdo novo do mod**, sem tocar em nada
que já existe em português oficial: as tabelas da tradução são
montadas sobre as tabelas oficiais pt do jogo base, injetando apenas
os textos novos traduzidos. Demônios e skills nativos continuam
exatamente como a Atlus os traduziu. Para mapear o que faltava,
comparamos as 37 tabelas de texto do mod com a pasta `BinTable` pt
oficial inteira — o inventário está em
[`docs/inventario-tabelas.md`](docs/inventario-tabelas.md).

## O que está traduzido

Estado atual: **release v1.2.0** (build interna v12), validada em
jogo — tradução completa mais a fusão normal liberada (veja abaixo).
Quem quer **só tradução**, sem mudança de gameplay, fica na
**release v1.1.0** (build interna v11, perfis expandidos dos
protagonistas). Tradução completa das 21 tabelas com buraco, com correções de lore após auditoria contra a
Megami Tensei Wiki e quebra de linha dos perfis corrigida (veja
[Qualidade](#qualidade-auditoria-e-correções)).

| Tabela | O que foi traduzido |
| --- | --- |
| `CharacterName` | **290 nomes de demônios** que só existem no mod, sem alterar nenhum nome nativo. |
| `DevilProfile` | **329 perfis** completos, com acentos: demônios novos e perfis reescritos pela mecânica **Chain Effect** ("Efeito em Cadeia"), inclusive em demônios do jogo base. |
| `SkillName` | **441 nomes de skills** ("Summon: X" virou "Invocar: X"; 8 nomes das Qadištu já oficiais em pt foram mantidos, ex.: "Mandato das Qadištu"). |
| `SkillHelpMess` | **371 descrições de skills**, com as tags do jogo (`<skill_tgt>`, `<skill_elm 0>` etc.) preservadas. |
| `LoadingMess` | **45 textos de tela de loading** com a lore dos demônios novos. |
| `DevilRace` | **7 raças novas**: Sagrado, Tenma, Onmyo, Invocador, Renomado, Bruxa e Ceifador. |
| `ItemName` / `ItemHelpMess` | **11 itens** (essências no padrão nativo "Essência de X") e **3 descrições**. |
| `GardenSpeechMsg_*` (13 tabelas) | Falas de jardim dos demônios novos, reaproveitando a tradução oficial equivalente. |

Texto nativo intacto (a Grã-Pixie continua "Grã-Pixie"), acentos
completos sem encurtar texto, e terminologia oficial do jogo
reaproveitada sempre que ela existe.

Fora de escopo: 20 das 37 tabelas do mod têm buraco zero (missão,
fala de NPC, tutorial já cobertos pelo pt oficial); textos fora das
tabelas BinTable (DLL/UE4SS, imagens, ícones) não são alcançados;
atualizações do mod podem exigir refazer inventário e mescla.

## Compatibilidade: conflito com o guest.pak

> **Aviso:** o **`guest.pak`** (outro mod) **conflita com o Demon
> Expansion** e derruba demônios novos para um template dummy em
> batalha: a **Holawaka** e a **Daphne**, por exemplo, aparecem com
> raça Divindade, nível 1, HP 48, nome "Jack Frost" e sem opção de
> recrutamento — mesmo com o modelo correto. Não é defeito do mod
> pai nem desta tradução: ao remover o `guest.pak`, os encontros
> voltam ao normal (confirmado em jogo em 2026-12-27). Se um demônio
> novo aparecer assim, teste sem outros mods na pasta `~mods`.
> Investigação completa em
> [`docs/holawaka-investigacao/`](docs/holawaka-investigacao/).

## Qualidade: auditoria e correções

A página do mod anuncia 155 demônios novos, mas as tabelas têm
**290 slots mod-only (286 nomes únicos)** — o restante são variantes
" A", duplicatas, protagonistas humanos, crossovers e chefes.
Auditamos os 290 contra a
[Megami Tensei Wiki](https://megamitensei.fandom.com/wiki/Megami_Tensei_Wiki):
**241 perfis conferem** (em geral cópias de compêndios oficiais).
Relatório demônio a demônio em
[`docs/auditoria-155-demonios.md`](docs/auditoria-155-demonios.md).

Correções aplicadas na v8 (só texto, sem inventar lore; antes/depois
em [`traducoes/correcoes-v8.json`](traducoes/correcoes-v8.json)):
perfil do **Helel** (era o compêndio do Satan), erros factuais
(Asahi, Susano-o, Nanashi, Macha, Taishakuten, Hiroko/Beth,
Wonder/Ren/Makoto, Akemi Nakajima, Ideo Hazama) e 5 grafias de nome.
Quem não tem perfil no mod (Sheeva, Marici, Samyaza, Sobek etc.)
ficou como o autor fez.

Na v9/v10 corrigimos o **overflow dos perfis do compêndio**: a caixa
de "História" não quebra linha sozinha, e os perfis traduzidos
vazavam para fora da tela. A v10 requebra cada parágrafo por
**largura real da fonte** (teto de 17,6 em e 34 caracteres por
linha), validada em jogo. Perfis nativos não foram tocados —
inclusive o do Koppa Tengu, que escapa da caixa até no pt oficial.

Na v11, os perfis dos **protagonistas de outros jogos** (heróis de
SMT I/II, Aleph, Flynn, Nanashi, Tadano, Raidou, protagonistas de
Persona, Dante, Bayonetta etc.), que no mod tinham uma linha só ou
até "???", foram expandidos com texto novo de fã, só no pt-BR:
origem factual de cada jogo e uma frase ligando ao tema de SMT V.
Fonte em [`traducoes/protagonistas-v11.json`](traducoes/protagonistas-v11.json).

Na v12, o projeto vai **além de tradução**: libera a **fusão normal**
dos demônios do mod. No mod, 144 dos 278 demônios novos usáveis
nunca aparecem como ingrediente na tabela de pares que o jogo
consulta (`UniteCombineTable`), então não têm match na fusão
diádica — a maioria só existe como fusão especial de receita única.
A v12 preserva **todos os 54.909 pares existentes** (receitas
especiais intactas) e anexa **33.250 pares novos** calculados pela
regra normal do próprio jogo (raça-resultado pela tabela de raças
da `UniteTable`; demônio = menor nível da raça-resultado a partir
da média dos ingredientes + 1, dentro do pool do jogo base — regra
que reproduz 28.494/28.494 pares base+base existentes). Resultado:
**278/278 demônios do mod viram ingrediente**. As raças novas sem
linha na tabela de raças (Sagrado, Onmyo, Invocador, Renomado,
Bruxa, Ceifador e as de protagonistas) usam uma raça-proxy
documentada no script, baseada nos jogos anteriores da franquia
(Famed e Reaper do SMT IV/Apocalypse e Strange Journey, Godly de
SMT II, Witch de Devil Summoner/Soul Hackers) e nos pares que o
próprio autor do mod gerou. É uma **mudança de equilíbrio nossa**,
não do autor do mod: demônio do mod continua saindo só pela receita
especial dele, mas depois pode ser usado como ingrediente como
qualquer outro. Detalhe e fontes em
[`scripts/build_final_v12.py`](scripts/build_final_v12.py).

## Versão antiga do mod

Também há tradução completa para uma **versão antiga do mod** (pak de
~1,15 GB, de 2025-03-09): **134 demônios novos** e **145 skills
novas** em 20 tabelas, sem Chain Effects, com as essências nos donos
daquela versão (Dante, Tiamat, Helel). Inventário em
[`docs/inventario-versao-antiga.md`](docs/inventario-versao-antiga.md).
O pak pai em `~mods` precisa ser o da versão correspondente — o
filho de uma não faz sentido sobre a outra. As releases trazem
só o pak pronto da Sp014; para a versão antiga, gere o pak a partir
das fontes (veja [Como gerar](#como-gerar-o-pak-a-partir-das-fontes)).

## Como funciona

Arquitetura **pai/filho** de paks, sem redistribuir nem modificar o
mod original:

- **Pai:** o `Demon Expansion.pak` original (~3,2 GB), intocado.
- **Filho:** o `zzDemonExpansion.pt-br_P.pak` (~6 MB na v1.1.0,
  ~17 MB na v1.2.0), só com as
  21 tabelas de texto traduzidas/mescladas — e, na v12, também a
  `UniteCombineTable` com a fusão normal liberada.

O jogo carrega os textos em português da pasta `L10N\pt` — **não**
`L10N\pt-BR` — e é lá que as tabelas do filho ficam, nos mesmos
caminhos relativos das originais. O nome começa com `zz` e termina
com `_P` para carregar **depois** do pai. Sem o pai, o filho sozinho
não funciona: ele não contém o mod, só os textos.

## Instalação (para quem só quer jogar)

**Baixe o pak pronto na página de
[Releases](https://github.com/vagnerbarbosa/smtv-demons-expansion-pack-pt-br/releases)**
— o arquivo é o `zzDemonExpansion.pt-br_P.pak`, validado em jogo.
A release atual é a **v1.2.0** (~17 MB, tradução + fusão normal
liberada); quem quer só tradução baixa a **v1.1.0** (~6 MB). As
notas de cada release, com tamanho e hashes para conferência,
estão em [`docs/RELEASE-v1.0.0.md`](docs/RELEASE-v1.0.0.md),
[`docs/RELEASE-v1.1.0.md`](docs/RELEASE-v1.1.0.md) e
[`docs/RELEASE-v1.2.0.md`](docs/RELEASE-v1.2.0.md).

Pré-requisitos: SMT5V (PC/Steam) com idioma em **português** e o mod
Sp014 instalado e funcionando. Depois é só copiar o pak filho para
`<SMT5V>\Project\Content\Paks\~mods`, ao lado do
`Demon Expansion.pak`, e abrir o jogo. Para remover, apague o pak
filho da pasta `~mods` — nada do jogo ou do mod é alterado.

> O pak pronto é distribuído **como asset das releases**, não
> versionado no git: o código do repo guarda só as **fontes**
> (textos, scripts e documentação), e o binário da release é gerado
> a partir delas.

## Como gerar o pak a partir das fontes

Você vai precisar de **FModel** (exportar as tabelas oficiais pt),
**UnrealPak** (empacotar) e **Python 3**. As tabelas binárias do
jogo e do mod não estão versionadas no git — você as extrai da sua
instalação (o único binário distribuído é o pak filho pronto, como
asset da release):

1. Exporte as tabelas oficiais pt do jogo base com o FModel
   (*Export Folder* → *Raw Data*, a partir de
   `Project/Content/L10N/pt/Blueprints/Gamedata/BinTable/`) para uma
   pasta `oficial-pt/` na raiz do repo.
2. Separe as tabelas em inglês do mod (`L10N/en/...` do pak dele)
   numa pasta `mod-en/` — e, para a versão antiga, as dela em
   `antiga-en/`. Para a v12, separe também, numa pasta `mod-fusao/`,
   a `UniteCombineTable.uexp`/`.uasset`, a `UniteTable.uexp` e a
   `NKMBaseTable.uexp` do pak do mod Sp014
   (`Project/Content/Blueprints/Gamedata/BinTable/...`).
3. Rode o gerador:

   ```text
   python scripts/build.py          # Sp014 (v12) + versão antiga
   python scripts/build.py sp014    # só a versão atual
   python scripts/build.py antiga   # só a versão antiga
   ```

   Por dentro é uma cadeia de etapas (`scripts/build_final_v3.py` …
   `v12.py` e `build_final_antiga.py`), cada uma validando a própria
   saída; as tabelas finais ficam em `build/final-v12/` (21 tabelas
   de texto + `UniteCombineTable`)
   e `build/final-antiga-v3/` (20 tabelas). Metadados das builds
   finais em [`docs/build-info-v10.json`](docs/build-info-v10.json) e
   [`docs/build-info-antiga-v3.json`](docs/build-info-antiga-v3.json).
4. Monte a estrutura do pak com as tabelas geradas
   (`.uexp` + `.uasset` de cada uma), respeitando os caminhos
   originais:

   ```text
   Project\Content\L10N\pt\Blueprints\Gamedata\BinTable\
   ├── Battle\Skill\SkillName, SkillHelpMess
   ├── Camp\Status\DevilProfile
   ├── Common\CharacterName, DevilRace, LoadingMess
   ├── Garden\SpeechType\GardenSpeechMsg_* (13 tabelas)
   └── Item\ItemName, ItemHelpMess
   Project\Content\Blueprints\Gamedata\BinTable\Unite\
   └── UniteCombineTable (só v12)
   ```

5. Empacote com o UnrealPak (comando em
   [`docs/comando-empacotar.txt`](docs/comando-empacotar.txt)); o
   `-create` precisa do caminho completo do arquivo de resposta.

## Detalhes técnicos

Relato completo em
[`docs/formato-e-reinjecao.md`](docs/formato-e-reinjecao.md). Resumo:

- Tabelas BinTable (`.uasset`/`.uexp`), entradas FString do Unreal:
  hash de 32 caracteres + texto. Acento vai em UTF-16LE; sem acento,
  ANSI/ASCII.
- **Primeira causa raiz** ("Corrupt data found"/crash): cada entrada
  carrega um `Size` em `offset_hash-31`, sempre `55 + payload do
  texto`. Mudar o comprimento sem atualizar o `Size` dessincroniza o
  parser. Com o `Size` (e cabeçalho/`.uasset`) ajustados, os textos
  têm **comprimento livre** — completos e com acentos.
- Tabelas em que o mod tem mais entradas que o pt oficial
  (`SkillName`/`SkillHelpMess`: 950 → 2000; `DevilRace`: 50 → 54)
  têm as extras **anexadas** a partir da tabela do mod.
- **Segunda causa raiz** (crash da v6): os prefixos anexados contêm
  índices **FName** do name map em inglês do mod, mas o filho usa o
  `.uasset` pt oficial, de name map menor — índice fora do mapa =
  crash na carga. A v7 remapeia esses índices e valida que todo
  FName das 21 tabelas está dentro do name map pt.
- Hashes diferem entre idiomas e não são validados contra o texto;
  a mescla mantém o hash da tabela base.

## Estrutura do repositório

54 arquivos versionados no git: só fontes (textos, scripts e
documentação). O pak filho pronto não fica no git — ele é asset
das releases.

```text
.
├── README.md                  # este documento
├── .gitignore                 # tabelas extraídas e build/ fora do repo
├── scripts/
│   ├── build.py               # gerador único: python scripts/build.py
│   ├── build_final_v3.py … build_final_v12.py
│   │                          # cadeia de etapas da versão Sp014
│   ├── build_final_antiga.py  # build da versão antiga do mod
│   └── parse_tabela.py        # parser das tabelas BinTable
├── traducoes/                 # textos traduzidos (fonte viva)
│   ├── lote-inicial.json, lote1.json, lote2.json, skills-v4.json
│   ├── correcoes-v8.json      # correções da auditoria de lore
│   ├── protagonistas-v11.json # perfis expandidos (v11)
│   ├── antiga.json            # textos da versão antiga
│   └── v6/                    # perfis, skills e loading/garden da v6
└── docs/
    ├── RELEASE-v1.0.0.md      # notas da release v1.0.0
    ├── RELEASE-v1.1.0.md      # notas da release v1.1.0 (só tradução)
    ├── RELEASE-v1.2.0.md      # notas da release v1.2.0 (atual)
    ├── formato-e-reinjecao.md # formato das tabelas e causas raiz
    ├── auditoria-155-demonios.md
    ├── auditoria-partes/      # auditoria demônio a demônio (6 partes)
    ├── holawaka-investigacao/ # conflito com o guest.pak
    ├── inventario-tabelas.md, inventario-versao-antiga.md
    ├── build-info-v10.json, build-info-antiga-v3.json
    ├── comando-empacotar.txt  # comando do UnrealPak
    └── skills-duvidosas.json
```

Fora do versionamento (veja o `.gitignore`), criadas localmente por
quem gera o pak: `oficial-pt/`, `mod-en/`, `antiga-en/` e `mod-fusao/` (tabelas de
terceiros extraídas da instalação) e `build/` (saída da geração).

## Contribuindo

Correções de tradução e atualização para novas versões do mod são
bem-vindas: abra uma **issue** descrevendo o texto atual, onde ele
aparece e a sugestão, ou um **pull request** a partir de uma branch
própria — nada vai direto para a `main`. Ao traduzir, reaproveite a
terminologia oficial em português e mantenha os perfis quebrados
por largura real da fonte (teto de 17,6 em e 34 caracteres por
linha), como na v10.

## Créditos e aviso legal

- *Shin Megami Tensei V: Vengeance*, seus textos e a tradução oficial
  para português são propriedade da **Atlus** / **SEGA**.
- O mod **Demons expansion pack** e seus textos originais são de
  **CC Sims**: https://gamebanana.com/mods/528162
- Esta é uma **tradução de fã, sem fins lucrativos e sem afiliação**
  com a Atlus, a SEGA ou o autor do mod. O projeto não distribui o
  jogo nem o mod original — distribui os textos traduzidos, os
  scripts de mescla, a documentação do processo e, como asset da
  release, o pak filho só com as tabelas traduzidas (e, na
  v1.2.0, a tabela de fusão com a fusão normal liberada).
- Se você é detentor de direitos sobre qualquer material aqui e quer
  que ele seja removido, abra uma issue ou entre em contato: o pedido
  será atendido.

