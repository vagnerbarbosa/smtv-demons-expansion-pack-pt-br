# SMT5V — Demon and Skill Expansion em pt-BR

![Status](https://img.shields.io/badge/status-validado%20em%20jogo-brightgreen)
![Idioma](https://img.shields.io/badge/idioma-pt--BR-blue)
![Plataforma](https://img.shields.io/badge/plataforma-PC%20%2F%20Steam-lightgrey)

Tradução para **português brasileiro** do conteúdo novo do mod
**Demon and Skill Expansion** para *Shin Megami Tensei V: Vengeance*
(SMT5V), na versão de PC (Steam).

> Projeto de fã, sem fins lucrativos e sem qualquer afiliação com a
> Atlus, a SEGA ou o autor do mod. Veja [Créditos e aviso legal](#créditos-e-aviso-legal).

## Sumário

- [Motivação](#motivação)
- [O que está traduzido](#o-que-está-traduzido)
- [O que ainda não está traduzido](#o-que-ainda-não-está-traduzido)
- [Como funciona](#como-funciona)
- [Instalação (para quem só quer jogar)](#instalação-para-quem-só-quer-jogar)
- [Como gerar o pak a partir das fontes](#como-gerar-o-pak-a-partir-das-fontes)
- [Detalhes técnicos](#detalhes-técnicos)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Contribuindo](#contribuindo)
- [Créditos e aviso legal](#créditos-e-aviso-legal)

## Motivação

*Shin Megami Tensei V: Vengeance* já tem tradução oficial para português
brasileiro — o jogo inteiro pode ser jogado em pt-BR. O problema aparece
ao instalar o mod **Demon and Skill Expansion**: ele adiciona demônios,
skills e uma mecânica nova (Chain Effect), mas só traz textos em inglês
e chinês. Na prática, quem joga em português passa a ver os demônios
novos, seus perfis e suas skills em inglês, quebrando a imersão bem no
conteúdo que o mod adiciona.

A ideia deste projeto é simples: **traduzir só o conteúdo novo do mod**,
sem tocar em nada que já existe em português oficial. As tabelas de
texto da tradução são montadas sobre as tabelas oficiais pt do jogo
base, injetando apenas os textos novos já traduzidos. Assim, demônios e
skills nativos continuam exatamente como a Atlus os traduziu — nome,
história e tudo — e só o que o mod criou aparece traduzido por nós.

## O que está traduzido

Estado atual: **v3 mesclada, validada em jogo**.

| Tabela | O que foi traduzido |
| --- | --- |
| `DevilProfile` | **66 perfis** completos, com acentos: os demônios novos do mod (Ares, Vesta, Sekhmet, Dullahan, Mammon, Melusine, Trish etc.) e os perfis reescritos pela mecânica **Chain Effect**, inclusive em demônios do jogo base. |
| `SkillName` | **70 nomes de skills** do mod traduzidos. Outros 8 (skills das Qadištu) já tinham nome oficial em português para a mesma skill — ex.: "Mandato das Qadištu" — e foram mantidos no oficial, em vez de retraduzidos. |
| `CharacterName` | **16 nomes de demônios novos** injetados, sem alterar nenhum nome nativo. |

Pontos importantes:

- **Texto nativo intacto.** A base das três tabelas é a oficial pt do
  jogo. A Grã-Pixie, por exemplo, continua "Grã-Pixie", com nome e
  história oficiais — nada volta para o inglês.
- **Acentos completos.** Os textos traduzidos não são encurtados nem
  perdem acento para caber no espaço original (veja
  [Detalhes técnicos](#detalhes-técnicos)).
- **Terminologia do jogo.** Sempre que o jogo base já tem um termo
  oficial em português, ele é reaproveitado em vez de inventarmos uma
  tradução paralela.

## O que ainda não está traduzido

Para ser transparente sobre o escopo atual:

- **Descrições de skills, itens, missões e demais tabelas do mod**
  (são dezenas de tabelas de texto) seguem como o mod as entrega, em
  inglês. Por enquanto, a tradução cobre perfis de demônios, nomes de
  skills e nomes de demônios.
- **88 skills duvidosas** (índices 1080–1179 da `SkillName`, listadas em
  [`skills-duvidosas.json`](skills-duvidosas.json)) ainda não foram
  traduzidas: é uma mistura de skills únicas do jogo base com possíveis
  skills novas do mod, e traduzir sem identificar cada uma arriscaria
  divergir do nome oficial em português.
- **Atualizações do mod** podem adicionar entradas novas ou mudar
  índices, o que exigiria refazer a mescla das tabelas.

## Como funciona

A tradução usa uma arquitetura **pai/filho** de paks, para não
redistribuir nem modificar o mod original:

- **Pai:** o `Demon Expansion.pak` original do mod (~3,2 GB), intocado,
  instalado normalmente.
- **Filho:** o `zzDemonExpansion.pt-br_P.pak` (poucos MB), contendo
  **só as três tabelas de texto** traduzidas/mescladas.

Detalhes que fazem isso funcionar:

- O jogo carrega os textos em português da pasta `L10N\pt` — **não**
  `L10N\pt-BR`. É dentro de `pt` que as tabelas do pak filho ficam, nos
  mesmos caminhos relativos das originais, sobrescrevendo apenas elas.
- O nome do pak filho começa com `zz` e termina com `_P` para garantir
  que ele carregue **depois** do pak pai na ordem de carregamento do
  jogo. Se carregasse antes, o mod sobrescreveria a tradução.
- Sem o pak pai presente, o filho sozinho não funciona — ele não contém
  o mod, só os textos.

## Instalação (para quem só quer jogar)

Pré-requisitos:

1. *Shin Megami Tensei V: Vengeance* instalado (PC/Steam), com o idioma
   do jogo em **português**.
2. O mod **Demon and Skill Expansion** instalado e funcionando — ou
   seja, o `Demon Expansion.pak` já presente na pasta de mods do jogo.

Com o pak filho em mãos, a instalação é só copiar um arquivo:

1. Coloque o `zzDemonExpansion.pt-br_P.pak` na pasta
   `<SMT5V>\Project\Content\Paks\~mods`, ao lado do
   `Demon Expansion.pak`.
2. Abra o jogo. Os perfis e nomes traduzidos já devem aparecer em
   português, e o restante continua no português oficial.

Para remover a tradução, basta apagar o `zzDemonExpansion.pt-br_P.pak`
da pasta `~mods`. Nada do jogo ou do mod é alterado.

> **Aviso honesto:** este repositório versiona as **fontes** da tradução
> (textos, scripts e documentação), não o pak pronto — os binários são
> derivados de arquivos do jogo e do mod, então não ficam no repo.
> Quem quiser usar a tradução hoje precisa gerar o pak seguindo a seção
> seguinte. Se um dia houver uma release com o pak pronto, ela será
> publicada aqui no GitHub.

## Como gerar o pak a partir das fontes

Você vai precisar de:

- **FModel** — para exportar as tabelas oficiais pt do jogo base.
- **UnrealPak** — para empacotar as tabelas geradas no pak filho.
- **Python 3** — para rodar o script de mescla.

Passo a passo:

1. **Exporte as tabelas oficiais pt** do jogo base com o FModel
   (botão direito no arquivo → *Export* → *Raw Data*), a partir de
   `Project/Content/L10N/pt/Blueprints/Gamedata/BinTable/`:
   - `Camp/Status/DevilProfile` (`.uasset` + `.uexp`)
   - `Battle/Skill/SkillName` (`.uasset` + `.uexp`)
   - `Common/CharacterName` (`.uasset` + `.uexp`)

   Guarde-as numa pasta `oficial-pt/`, ao lado dos scripts.

2. **Separe as tabelas em inglês do mod** (`DevilProfile`, `SkillName` e
   `CharacterName` de `L10N/en/...` do pak do mod) e as tabelas
   intermediárias que o script espera — os caminhos exatos estão no
   cabeçalho e no corpo de
   [`build_final_v3.py`](build_final_v3.py). Nenhum desses binários está
   neste repositório, por serem arquivos de terceiros.

3. **Gere as tabelas mescladas:**

   ```text
   python build_final_v3.py
   ```

   O script injeta os textos traduzidos sobre a base oficial pt e grava
   o resultado em `final-v3/` (as três tabelas `.uexp`/`.uasset` e o
   `build-info-v3.json` com os metadados da geração).

4. **Monte a estrutura do pak** com as tabelas geradas, respeitando os
   caminhos originais:

   ```text
   Project\Content\L10N\pt\Blueprints\Gamedata\BinTable\
   ├── Battle\Skill\SkillName.uasset / .uexp
   ├── Camp\Status\DevilProfile.uasset / .uexp
   └── Common\CharacterName.uasset / .uexp
   ```

5. **Empacote com o UnrealPak**, gerando o pak filho direto na pasta de
   mods do jogo (comando também em
   [`comando-teste.txt`](comando-teste.txt), com placeholders):

   ```text
   cd <pasta-do-UnrealPak>
   .\UnrealPak.exe "<SMT5V>\Project\Content\Paks\~mods\zzDemonExpansion.pt-br_P.pak" -create="<pasta-do-UnrealPak>\teste-response.txt"
   ```

   O arquivo de resposta (`teste-response.txt`) aponta para a pasta com
   a estrutura do passo 4. Note que o `-create` precisa do caminho
   completo do arquivo de resposta; só o nome não funciona.

## Detalhes técnicos

Resumo do que foi descoberto mexendo nas tabelas — o relato completo,
com o histórico de testes em jogo, está em
[`FORMATO-E-REINJECAO.md`](FORMATO-E-REINJECAO.md).

- As tabelas de texto são arquivos BinTable (`.uasset`/`.uexp`) com
  entradas no formato FString do Unreal: um hash de 32 caracteres
  seguido do texto. Texto com acento é gravado em UTF-16LE (comprimento
  negativo); sem acento, em ANSI/ASCII.
- **A causa raiz dos erros** ("Corrupt data found" e crash na abertura)
  nas primeiras tentativas: cada entrada carrega um campo `Size` nas
  suas FPropertyTags serializadas, em `offset_hash-31`, sempre igual a
  `55 + payload do texto`. Mudar o comprimento de um texto sem
  atualizar esse `Size` dessincroniza o parser do jogo. Não era o
  tamanho total do arquivo, nem os acentos.
- Com o `Size` atualizado por entrada (e os tamanhos do cabeçalho e do
  `.uasset` ajustados), os textos traduzidos podem ter **comprimento
  livre** — completos e com acentos. Isso foi validado em jogo.
- A `SkillName` oficial pt tem **950 entradas**, contra **2000** na do
  mod. As entradas 950–1999 são anexadas a partir da tabela do mod (com
  os nomes traduzidos onde aplicável) e a contagem de entradas no
  cabeçalho (int32 no offset 33) é atualizada de 950 para 2000.
  Também validado em jogo.
- Os hashes das entradas diferem entre idiomas e não são validados
  contra o texto; a mescla mantém o hash da tabela base de cada
  entrada.

## Estrutura do repositório

| Arquivo/pasta | O que é |
| --- | --- |
| `README.md` | Este documento. |
| `FORMATO-E-REINJECAO.md` | Formato das tabelas BinTable, causa raiz dos erros, técnicas usadas (slot exato na v2, mescla + comprimento livre na v3) e resultados dos testes em jogo. |
| `extraido/` | Textos extraídos das tabelas em inglês do mod, em JSON (`CharacterName`, `DevilProfile`, `SkillName`). |
| `traducao-lote1.json` | Primeiro lote de traduções: perfis dos demônios novos, nomes de demônios e nomes de skills novas/Chain Effect. |
| `traducao-lote2.json` | Segundo lote: perfis Chain Effect restantes e ajustes. |
| `skills-duvidosas.json` | As 88 skills ainda não identificadas/traduzidas (índices 1080–1179). |
| `build_final_v2.py` | Gerador da v2 (tradução no slot exato sobre as tabelas inglesas do mod; passou em jogo, mas os textos nativos voltavam ao inglês). Mantido como referência histórica. |
| `build_final_v3.py` | Gerador da v3 atual (mescla sobre as tabelas oficiais pt). |
| `final-v3/build-info-v3.json` | Metadados da geração v3: quais entradas usaram slot exato e quais usaram comprimento livre, por tabela. As tabelas binárias geradas não são versionadas. |
| `comando-teste.txt` | Comando de empacotamento com o UnrealPak, com placeholders genéricos. |

## Contribuindo

Correções de tradução, identificação das skills duvidosas e tradução de
novas tabelas são bem-vindas:

- Achou um erro ou tem uma sugestão? Abra uma **issue** descrevendo o
  texto atual, onde ele aparece no jogo e a sugestão.
- Quer mandar a correção direto? Abra um **pull request** a partir de
  uma branch própria — nada vai direto para a `main`.
- Ao traduzir, reaproveite a terminologia oficial do jogo em português
  sempre que ela existir, e mantenha os textos dos perfis em linhas
  curtas, como no original, para não estourar o layout do menu.

## Créditos e aviso legal

- *Shin Megami Tensei V: Vengeance*, seus textos e a tradução oficial
  para português são propriedade da **Atlus** / **SEGA**.
- O mod **Demon and Skill Expansion** e seus textos originais são do
  **autor do mod**.
- Esta é uma **tradução de fã, sem fins lucrativos e sem afiliação**
  com a Atlus, a SEGA ou o autor do mod. O repositório não distribui o
  jogo nem o mod — apenas os textos traduzidos, os scripts de mescla e a
  documentação do processo.
- Se você é detentor de direitos sobre qualquer material aqui e quer
  que ele seja removido, abra uma issue ou entre em contato: o pedido
  será atendido.
