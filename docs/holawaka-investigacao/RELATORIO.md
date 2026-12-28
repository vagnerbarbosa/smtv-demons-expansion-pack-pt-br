# Bug Holawaka — investigação de causa raiz (2026-12-27)

> **Conclusão final (2026-12-27): a causa era conflito com o
> `guest.pak` (outro mod instalado junto), confirmado em jogo ao
> removê-lo — os encontros novos voltaram ao normal. Não era defeito
> do mod pai nem da tradução.** O relato abaixo é o registro da
> investigação até essa confirmação: ele elimina, com evidência,
> nome/padding/hash/label/idioma/tabela de encontro como causa, o que
> é justamente o que apontava para um fator externo aos dados do mod.

Sintoma: Holawaka selvagem (modelo correto) exibe "Jack Frost", raça
Divindade, Nv1, HP48, não recrutável. Vanilla no lugar vem Mokoi;
só pak pai em pt = Jack Frost; com o pak filho v8 (nome injetado)
continua Jack Frost.

## Evidência nova desta rodada

### CharacterName (pt oficial × mod en × base JP × v8)
- Entrada 1046: texto v8 `Holawaka` (+padding); prefixo de 429 bytes
  idêntico pt/en/v8 exceto o byte de Size; MessageID=1046;
  MessageLabel=(302,1047)=`NotUsed_CHR_NAME_1046` nos três idiomas.
- 290 mod-only: TODOS com label `NotUsed_CHR_NAME_*` (271 genérico
  índice 302 + Number=idx+1; 19 específicos `NotUsed_CHR_NAME_0xx`).
  495 nativos pt: TODOS `CHR_NAME_*` (213 genérico índice 5 +
  Number=idx+1; 282 específicos). Correlação perfeita.
- Hash é por idioma (0 hashes em comum jp/en/pt, inclusive Jack
  Frost/Mokoi): nenhum dado não-localizado pode referenciar um hash
  canônico. Hash como chave é improvável.
- DevilProfile/LoadingMess têm o mesmo padrão de label NotUsed nos
  mod-only, mas o perfil da Sekhmet exibiu traduzido: compêndio/
  perfil resolve por índice/MessageID; a placa de batalha, não.

### NKMBaseTable (parâmetros, não-localizada, do mod)
- TBCR, 5 seções; seção 1 = 1201 registros de 464 bytes.
  Registro 1046: ID=1046, campo1=1046, raça(byte 8)=13 (Celestial),
  nível=11, HP=75. Registro 63 (Mahamayuri): raça=10 (Divindade),
  nível=60, HP=320.
- A tela mostra Divindade/Nv1/HP48 — NÃO bate com o registro 1046
  (Celestial/Nv11/HP75). Bate em raça com a Mahamayuri (63) e com
  dezenas de registros dummy (raça 10, Nv1, campo1=58=Jack Frost).
- DevilUIGraphicsTable: gráfico dev519 é exclusivo do ID 1046;
  o modelo em batalha é o dela, mas modelo de batalha pode vir do
  ator de encontro, não dessa tabela de UI.

## Hipóteses confrontadas
(a) **Label NotUsed filtrado no lookup de batalha** — forte pela
correlação perfeita e pelo perfil funcionar por outro caminho.
Furo: o mod en tem o mesmo label; se filtrado, quebra em inglês
também — premissa "funciona em inglês" nunca confirmada.
(b) Hash pt inválido — fraco (hash é por idioma, sem canônico).
(c) Outra tabela/registro — NameSort é numérica sem strings;
DevilUIGraphics só devXXX; não há outra tabela de nomes.
(d) **Encontro usa outro ID** (dummy raça10/Nv1 ou Mahamayuri 63)
com modelo da Holawaka — forte pelos dados de tela (raça/nível/HP
não batem com o registro 1046; não recrutável; nem deveria estar
ali). Se for isso, nenhuma edição na entrada 1046 resolve; o nome
vem do ID do encontro, cujo slot é NOT USED -> fallback Jack Frost
(campo1=58 nos dummy é literalmente Jack Frost).
(e) DLL/UE4SS registra nomes só p/ idiomas suportados — possível;
explicaria en funcionar com label NotUsed e pt não. Indistinguível
de (a) sem o teste em inglês.

## Plano de testes (ordenado por custo)
0. **Só pak pai, jogo em inglês**, olhar a Holawaka. Jack Frost em
   en = mod quebrado em todo idioma, (a)/(d) sobem. Holawaka em en
   = (e) ou hash/lang-registro.
   Bônus grátis: em pt com v8, olhar nome de outro mod-only no
   compêndio/fusão (Krishna/Sekhmet) e em batalha se aparecer —
   separa "só este encontro" de "todos os mod-only".
1. **B-label-1046** (2 bytes): virou Holawaka = (a) confirmada,
   aplicar F-label-todos-290. Continuou = (a) sozinha não é.
2. **A-hash-1046**: virou = hash é o mecanismo (improvável).
3. **C-hash-label-1046**: só se A e B falharem isolados.
4. **E-controle-mokoi-notused**: Mokoi vira Jack Frost = label é
   causal em nativo, prova (a) mesmo se B falhar por (d).
5. **D-en-inteira-pt** (pak conferido presente antes de abrir):
   virou = algo na tabela en; continuou = registro externo/DLL (e)
   ou ID de encontro (d).
Se tudo falhar: é (d) — caçar a tabela de encontro/spawn do mod
(Blueprints\Battle/Map/Character no pak pai) e o ID que ela usa;
correção seria no pak pai ou injetar nome no slot desse ID.

Arquivos prontos em testes/ (gerar-testes.py, manifest.json):
A-hash-1046, B-label-1046, C-hash-label-1046, D-en-inteira-pt,
E-controle-mokoi-notused, F-label-todos-290. Montar um de cada vez
em Common\CharacterName.uexp/.uasset, empacotar, conferir pak em
~mods, abrir e olhar a mesma Holawaka.

## Desfecho

Com o `guest.pak` removido e o pak pai Sp014 restaurado, Holawaka e
Daphne aparecem corretamente em batalha, com nome, raça, nível e
recrutamento normais. Fica a nota de compatibilidade: **o `guest.pak`
conflita com o Demon Expansion e derruba demônios novos para o
template dummy** (Divindade, Nv1, HP48, nome "Jack Frost", não
recrutável). Se um demônio novo aparecer assim, o primeiro passo é
testar sem outros mods na pasta `~mods`.
