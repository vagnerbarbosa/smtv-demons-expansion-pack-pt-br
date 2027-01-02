# Tradução pt-BR v1.0.0 — pak pronto para baixar

Primeira release com o pak de tradução pronto: **`zzDemonExpansion.pt-br_P.pak`**
(6.275.988 bytes, ~6,0 MiB), validado em jogo.

- MD5: `57bfb3796403a737355c4d69e1bd6b9c`
- SHA-256: `24bd9e7138b373fa34d29284920daf33a104d4a1a0ed5dc39d4382ee5bf4fd4b`

## O que é

Tradução para **português brasileiro** do conteúdo novo do mod
**Demons expansion pack** (Demon and Skill Expansion), de **CC Sims**,
para *Shin Megami Tensei V: Vengeance* (PC/Steam). Página do mod:
https://gamebanana.com/mods/528162 — versão de referência: **Sp014**.

O mod não suporta pt-BR; sem esta tradução, os demônios, perfis e skills
novos aparecem em inglês (ou como placeholder) para quem joga em
português. Esta tradução cobre **só o conteúdo novo do mod**: tudo que já
existe no português oficial do jogo base continua exatamente como a Atlus
traduziu.

Conteúdo traduzido (21 tabelas de texto):

- **290 nomes de demônios** que só existem no mod;
- **329 perfis** do compêndio, com acentos e quebra de linha corrigida
  para caber na caixa de "História" (inclui os perfis reescritos pela
  mecânica **Chain Effect**);
- **441 nomes de skills** e **371 descrições**;
- **45 textos** de tela de loading, **7 raças novas** (Sagrado, Tenma,
  Onmyo, Invocador, Renomado, Bruxa e Ceifador), **11 itens** e
  **3 descrições de item**, e as falas de jardim dos demônios novos.

Os dados dos demônios novos foram auditados contra a
[Megami Tensei Wiki](https://megamitensei.fandom.com/wiki/Megami_Tensei_Wiki)
e os erros encontrados foram corrigidos (ex.: o perfil do Helel, que no
mod era o texto do Satan). Detalhes no README do repositório.

## Instalação (arquitetura pai/filho)

A tradução **não** redistribui nem modifica o mod original. São dois
arquivos lado a lado na pasta de mods:

- **Pai:** o `Demon Expansion.pak` original do mod (~3,2 GB), intocado —
  baixe e instale a partir da página do mod;
- **Filho:** o `zzDemonExpansion.pt-br_P.pak` desta release (~6 MB),
  contendo só as 21 tabelas de texto traduzidas. O nome começa com `zz`
  e termina com `_P` para carregar **depois** do pai.

Pré-requisitos:

1. *Shin Megami Tensei V: Vengeance* instalado (PC/Steam), com o idioma
   do jogo em **português**.
2. O mod **Demon and Skill Expansion** (Sp014) instalado e funcionando.

Instalação:

1. Baixe o `zzDemonExpansion.pt-br_P.pak` anexado a esta release.
2. Coloque-o em `<SMT5V>\Project\Content\Paks\~mods`, ao lado do
   `Demon Expansion.pak`.
3. Abra o jogo. Os textos novos já devem aparecer em português.

Para remover a tradução, basta apagar o `zzDemonExpansion.pt-br_P.pak`
da pasta `~mods`. Nada do jogo ou do mod é alterado. Sem o pak pai, o
filho sozinho não funciona — ele não contém o mod, só os textos.

## Compatibilidade

- **Conflito conhecido com o `guest.pak`:** com esse outro mod presente,
  demônios novos do Demon Expansion podem aparecer quebrados em batalha
  (template vazio: raça Divindade, nível 1, nome "Jack Frost", não
  recrutável). É conflito entre mods, não defeito desta tradução nem do
  Demon Expansion — remover o `guest.pak` resolve.
- Versão do mod de referência: **Sp014**. Versões futuras do mod podem
  exigir uma nova versão desta tradução. Para a versão antiga do mod
  (anterior ao bloco de demônios 958+), o repositório traz as fontes da
  tradução correspondente (`final-antiga-v3/`), sem pak pronto nesta
  release.

## Créditos e aviso legal

Projeto de fã, sem fins lucrativos e sem qualquer afiliação com a Atlus,
a SEGA ou o autor do mod. *Shin Megami Tensei* é marca da Atlus/SEGA; o
mod Demon and Skill Expansion é obra de CC Sims. Os textos traduzidos são
derivados dos textos do jogo e do mod; o pak filho contém apenas as
tabelas de texto mescladas sobre o português oficial.
