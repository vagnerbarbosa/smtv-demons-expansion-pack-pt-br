# Auditoria dos demônios novos — Demon and Skill Expansion (SMT5V) × Megami Tensei Wiki
Data: 2026-12-27. Pedido: validar, com infos e imagens da
https://megamitensei.fandom.com/wiki/Megami_Tensei_Wiki , se os 155 demônios
novos do mod (GameBanana, CC Sims, Sp014) estão com os dados corretos.
Nada foi alterado; auditoria somente leitura.

## O número 155 não se reproduz das tabelas — auditei o superconjunto
Cruzando CharacterName do mod (en) com a oficial pt por índice, há **290 slots
mod-only** (nome real no mod, NOT USED no pt oficial), **286 nomes únicos**.
Os 155 anunciados na página são, ao que tudo indica, a contagem de "novos
jogáveis" do autor em algum momento da descrição — as tabelas atuais têm mais:
30 variantes com sufixo " A" (modelo alternativo, nome não canônico),
duplicatas (Shiva 940/1198, Pixie A 942/1197, Angel 1011/1199/1200),
protagonistas humanos e crossovers (Dante, Bayonetta, Raidou, Flynn, Nanashi,
Asahi, Ren Amamiya, Makoto Yuki, Wonder, heróis de SMT I/II, Elizabeth,
Margaret, Tao, Yoko...), chefes e nativos do SMT5 reaproveitados
(Gabriel/Michael/Uriel/Raphael, Shiva, Vishnu, Metatron, Angel...).
Para não deixar nenhum de fora, auditei **todos os 290 slots** contra a wiki:
existência/canon, grafia, raça canônica e se o perfil (DevilProfile en)
bate com a lore. Tabelas completas nas seções por faixa, com link da wiki
por demônio (onde a busca só retornou a megatenwiki.com, está indicado).

**Limitação honesta — raça no mod:** a atribuição de raça por demônio não está
nas tabelas L10N extraídas (DevilRace só traz os nomes das raças). Portanto
não foi possível comparar raça-mod × raça-canônica demônio a demônio a partir
dos arquivos; a raça canônica está listada linha a linha para conferência em
jogo. A única divergência de raça confirmada em tela é a conhecida:
**Holawaka (1046) exibe Divindade; canônica é Flight** — e o modelo dela
confere com a arte clássica (não é Mahamayuri, 63, Deity, perfil correto).
As raças novas do mod (Godly, Tenma, Onmyo, Summoner, Famed, Witch, Reaper)
têm precedente canônico parcial: Godly/Tenma existem na série (Sabaoth/Elohim/
Shaddai são Godly; Indrajit/Mahakala, Tenma em alguns jogos).

## Resultado geral (290 slots)
- **Perfil confere com a wiki: 241**
- **Parcial: 32** (lore principal certa; acréscimo do mod, texto genérico ou
  afirmação não confirmada)
- **Perfil trocado: 1 — Helel (18)**
- **Sem perfil / genérico / não verificado: 16**
- Sem página canônica na wiki: Sheeva (1089, criação do mod), Nephthys (1068)
  e Mormo (1070) sem página de demônio; Koga Saburo (252) página stub vazia.
- Maioria dos perfis são cópias literais de compêndios oficiais (Dx2, SMT IV/
  IV Apocalypse, Strange Journey, SMT V, Persona) — ou seja, os dados de lore
  estão em geral corretos porque vieram da própria Atlus.
- Padrão recorrente: prefixo "Chain Effect: ..." (descrição de skill do mod)
  embutido no início de vários perfis — não é erro de lore, mas contamina o
  texto do compêndio (ex.: Ardha, Botis, Sabaoth, Elohim, Shaddai, Baal Zebul,
  Lugh, Bai Suzhen, Ame no Futotama, Hachiman, Nyx, Kali A, Metatron,
  Cu Chulainn A, Otohime, Albion, Sarasvati A, Ukano Mitama).

## Casos problemáticos (com evidência)
| índice | caso | problema |
|---|---|---|
| 18 | Helel | **Perfil trocado**: texto é o compêndio do Satan (SMT5V), palavra por palavra. Helel = forma angelical de Lucifer; Satan e Lucifer são entidades distintas/adversárias na série. Único erro duro de lore. |
| 1046 | Holawaka | Raça em tela Divindade × canônica Flight; aparece onde vanilla vem Mokoi, não recrutável. Modelo e perfil corretos. Bug do mod pai. |
| 1089 | Sheeva | Sem canon: nenhuma página na wiki; lenda inventada pelo mod (Parvati cria um Frost à imagem de Shiva). |
| 1068/1070 | Nephthys / Mormo | Sem página de demônio na wiki (só menções); raça não verificada; lore genérico correto. Prováveis adições originais do mod. |
| 783, 942, 963, 1011, 1120, 1134, 1197 | Marici, Pixie A, Samyaza, Angel, Sobek, Kaiming Shou, Pixie A | Sem perfil (null) na tabela do mod. |
| 177, 985 | Lost Name, Tadano Hitonari | Perfil é só "???". Lost Name é Pascal (Beast, Dx2); Tadano é o protagonista de Strange Journey. |
| 399, 419, 429 | Wonder, Ren Amamiya, Makoto Yuki | Mesmo perfil genérico de uma frase; protagonistas humanos de Persona, sem raça de demônio. |
| 1008, 1010 | Hiroko, Beth | Perfil idêntico ao do Aleph ("Main Character of SMT II") — impreciso, são heroínas. |
| 1092 | Asahi | Perfil diz "Main Character of SMT IV Apocalypse" — errado, o protagonista é Nanashi. |
| 549 | Taishakuten | Perfil duplicado do Indra (547); sem página/raça próprias (nome budista de Indra). Suspeita de modelo/perfil copiado. |
| 1027, 1072 | Macha, Macha A | Desfecho do perfil repete o de Nemhain (1030) — contaminação entre as irmãs da Morrigan. |
| 1024 | Albion | Perfil começa com descrição de skill (Chain Effect) antes da lore; lore em si confere. |
| 894 | Tiamat | Perfil admite aparência diferente por "acidente no Summoning Portal" — evidência interna de modelo/aparência emprestada, aparentemente intencional. |
| 1095 | Asterius | Modelo é palette swap do Minotaur (wiki). |
| 92 | Maya | Risco de homônimo: perfil é Maya hindu (Night); existe Maya maia (Dragon). Só o modelo em jogo descarta troca. |
| 349 | Mitra-Buddha | Perfil é da forma de Maitreya; se o modelo for o Mitra do SMT5, há desencontro (não provado). |
| 389, 999 | Susano-o, Susano-o A | Perfil diz nascido de Izanagi e Izanami (mito: só Izanagi, após Yomi); em SMT5 ele é a identidade de Aogami — modelo reaproveitado. |
| 1034 | Nanashi | Parágrafos finais do perfil não confirmados — aparente invenção do mod. |
| 1083, 1100 | Akemi Nakajima, Ideo Hazama | Núcleo correto, textos épicos enfeitados não verificados como cânone. |
| 277 | Asura | Perfil descreve a classe dos asuras, não o indivíduo Asura Lord. |
| 185 | Baal Zebul | Nome da forma humana, perfil da forma mosca de Beelzebub. Mesma entidade, formas diferentes. |
| 1199, 1200 | Angel, Angel | Duplicata exata de nome e perfil (além do 1011 sem perfil). |
| 30 slots | variantes " A" | Sufixo não canônico; forma normal já existe no jogo base em vários casos. Indica modelo alternativo — conferir visual em jogo, não é por si evidência de troca. |

Grafias divergentes menores (nome no mod × cânone): Athena→Pallas Athena,
Jack The Ripper→Jack Ripper, Raidou sem XIV, Morrigan/Morrighan,
Frost ACE→Frost Ace, Hari-Hara→Harihara, Vishnu Flynn→Vishnu-Flynn,
Samyaza→Shemyaza (página), Beiji-Weng→Hokuto Seikun, Nian→Nian Shou,
Kikuri Hime→Kikuri-Hime, The Frost Five→Frost Five, Tao Tie→Taotie,
Yaksa→Yaksha. Typos internos de perfil estão anotados linha a linha nas
tabelas (ex.: "Scharzwald", "Buddism", "ith" em Tiamat, "Cthulu" em Old Ones).

## Conclusão
No geral, sim: os dados estão corretos — 241 de 290 perfis conferem com a
wiki, em geral por serem textos oficiais de compêndio. Os problemas reais são
pontuais: 1 perfil trocado (Helel), 1 raça divergente confirmada em tela
(Holawaka), 1 criação sem canon (Sheeva), 2 sem página (Nephthys, Mormo),
7 sem perfil, 2 com "???", duplicatas e textos genéricos de protagonistas,
e o prefixo Chain Effect contaminando vários perfis. Modelo trocado
confirmado: nenhum além dos casos conhecidos/suspeitos listados
(Asterius palette swap, Tiamat aparência alternativa, Maya a conferir).

---
# Auditoria SMT — Parte 1/6 (mod Demon and Skill Expansion, SMT5V)

Fonte: Megami Tensei Wiki (megamitensei.fandom.com), via busca; onde a busca só retornou a wiki nova (megatenwiki.com), o link é dela e está indicado. Veredito do perfil: sim / parcial / trocado / sem perfil.

| índice | nome no mod | wiki (link) | raça canônica | perfil confere? | observações |
|---|---|---|---|---|---|
| 3 | Ardha | https://megamitensei.fandom.com/wiki/Ardha | Deity | sim | Texto do compêndio de Persona 5 (Shiva+Parvati, Shaktism). Prefixo "Chain Effect: Order Crest…" é descrição de skill do mod, não lore. |
| 5 | Mahakala | https://www.megatenwiki.com/index.php?title=Mahakala&diff=next&oldid=298873 (megatenwiki; busca não retornou Fandom) | Deity (Devil Survivor, Majin Tensei); Tenma (SMT1, Dx2, Majin Tensei II) | sim | Texto idêntico ao de Devil Survivor: Overclocked. |
| 6 | Sati | https://megamitensei.fandom.com/wiki/Sati | Megami (SMT3, Imagine); Deity (Digital Devil Saga 1/2) | sim | Texto idêntico ao compêndio de SMT3. |
| 10 | Vairocana | https://www.megatenwiki.com/index.php?title=Vairocana&oldid=309501 (megatenwiki; busca não retornou Fandom) | Deity (maioria, incl. Dx2); Tenma (SMT1 Super CD-ROM²) | sim | Perfil funde Virocana, rei Asura hindu (filho de Prahlada, pai de Bali, inimigo de Indra), com Vairocana/Dainichi Nyorai budista. A wiki nota que a franquia identifica os dois como o mesmo ser — a conflação é canônica da franquia, embora sejam figuras distintas fora dela. |
| 18 | Helel | https://megatenwiki.com/index.php?title=Lucifer&oldid=355194&mobileaction=toggle_view_mobile (megatenwiki) e https://megamitensei.fandom.com/wiki/Satan | Helel é a forma angelical de Lucifer (nome usado em Persona); Lucifer é Tyrant na maioria dos jogos, Devil (SMT3 Maniax/SMT5V), Matter (SMT5/Vengeance), Deity (MT2 aliado) | **trocado** | **O profile_en é, palavra por palavra, o compêndio do Satan no SMT5: Vengeance** ("angel of darkness… name means adversary… serpent that tempted Adam and Eve… accuser angel… Book of Job"). Em Megami Tensei, Satan e Lucifer/Helel são entidades distintas (Satan é servo de YHVH e adversário de Lucifer). Perfil trocado confirmado. |
| 33 | Xi Wangmu | https://megamitensei.fandom.com/wiki/Xi_Wangmu | Lady (maioria); Femme (Devil Survivor 2 Record Breaker); "Seioubo" em Persona | sim | Texto idêntico ao compêndio de Strange Journey. |
| 48 | Raidou Kuzunoha | https://megamitensei.fandom.com/wiki/Raidou_Kuzunoha_XIV | Summoner (Soul Hackers 3DS; Dx2 como "Raidou Kuzunoha & Gouto") | sim | Nome canônico completo: **Raidou Kuzunoha XIV** (mod omite o XIV). **Protagonista humano** de Devil Summoner (detetive da Agência Narumi, parceiro do gato Gouto) — modelo de protagonista humano, não demônio comum. |
| 49 | Queen Frost | https://megamitensei.fandom.com/wiki/Queen_Frost | Yoma | sim | Criação original da franquia (anime DeviChil, como "Frost Queen"; contrapartida do King Frost). Texto idêntico ao compêndio do Dx2. |
| 50 | Gozu-Tennoh | https://megamitensei.fandom.com/wiki/Gozu-Tennoh | Deity | sim | Texto idêntico ao compêndio do Dx2; grafia "Gozutennou" em SMT4. |
| 61 | Varuna | https://megamitensei.fandom.com/wiki/Varuna | Asura (Digital Devil Saga 1/2, como Atma Avatar "Varna" de Serph); fora isso, só Persona (arcana) | sim | Perfil bate com a seção History da wiki (guardião do rta, ~12 hinos no Rig Veda). |
| 62 | Seraph | https://megamitensei.fandom.com/wiki/Seraph_(demon) | Herald (SJ, SMT4/4A, Dx2, Imagine); Divine (Devil Children) | sim | "Burning ones", seis asas, quatro cabeças. Não confundir com a raça Seraph (dos Hallel, índices 208/209). |
| 63 | Mahamayuri | https://megamitensei.fandom.com/wiki/Mahamayuri | Deity | sim | Texto idêntico ao compêndio de SMT4 Apocalypse (Kujaku Myo-o, pavão). |
| 73 | Kalki | https://megamitensei.fandom.com/wiki/Kalki | Deity (Fury em Giten) | sim | Décimo/último avatar de Vishnu, cavalo branco, fim do Kali Yuga. |
| 74 | Morrigan | https://megamitensei.fandom.com/wiki/Morrigan | Flight (SMT2, if..., NINE, Dx2 — no Dx2 grafado **Morrighan**); Wild Bird (Imagine); Joma (Majin Tensei II) | sim | Deusa celta da guerra, "Great Queen"; episódio com Cu Chulainn bate com a wiki. O próprio perfil usa a grafia Morrighan. |
| 90 | Astaroth | https://megamitensei.fandom.com/wiki/Astaroth | Tyrant (quase tudo); Vile (MT1) | sim | Variante do texto de SMT4 (duque do Inferno, 40 legiões, origem em Astarte). |
| 91 | Botis | https://megamitensei.fandom.com/wiki/Botis | Fallen | sim | 17º espírito da Goetia, víbora, 60 legiões. Prefixo "Chain Effect: Dark Eclipse Voltage…" é skill do mod. |
| 92 | Maya | https://megamitensei.fandom.com/wiki/Maya_(demon,_Hindu) | Night (versão hindu: SJ, SMT4/4A, Dx2) | sim | Personificação hindu da Ilusão. **Risco de homônimo**: existe outra Maya, maia, raça Dragon (SMT1/2, if...) — https://megamitensei.fandom.com/wiki/Maya_(demon,_Mayan). Se o modelo do mod for um dragão de duas cabeças, é modelo trocado; pelo perfil, é a hindu. |
| 93 | Black Maria | https://megamitensei.fandom.com/wiki/Black_Maria | Lady (maioria); Entity (Imagine, Soul Hackers); Megami (Devil Survivor) | sim | Texto idêntico ao compêndio de Strange Journey. |
| 101 | Indrajit | https://megamitensei.fandom.com/wiki/Indrajit | Tenma (SMT1, Dx2); Fury (if..., NINE); Destroyer (Imagine); Vile (Majin Tensei II) | sim | Filho de Ravana, nome original Meganada/Meghanada, nomeado por Brahma após vencer Indra. |
| 102 | Vivian | https://megamitensei.fandom.com/wiki/Vivian | Fairy | sim | Lady of the Lake, guardiã de Lancelot, deu Excalibur a Arthur. |
| 109 | Baldur | https://megamitensei.fandom.com/wiki/Baldur | Genma (SMT4/4A, Dx2); Bel em Devil Survivor, como **Beldr** | sim | Texto idêntico ao compêndio de SMT4 (visco, Hod, Thokk). |
| 110 | Sabaoth | https://megamitensei.fandom.com/wiki/Sabaoth | Godly (SMT2, Dx2) | sim | Um dos três avatares/nomes de YHVH; texto do Dx2 (Netzach/Hod). Prefixo Chain Effect é skill do mod. |
| 123 | Asherah | https://megamitensei.fandom.com/wiki/Asherah | Lady | parcial | Texto é o perfil oficial do Dx2, mas afirma "also know[n] as Astarte", enquanto a History da wiki enfatiza que Asherah e Astarte são deusas distintas frequentemente confundidas. |
| 124 | Elohim | https://megamitensei.fandom.com/wiki/Elohim | Godly | sim | Texto idêntico ao compêndio do Dx2. Prefixo Chain Effect é skill do mod. |
| 125 | Shaddai | https://megamitensei.fandom.com/wiki/Shaddai | Godly | sim | Texto idêntico ao compêndio do Dx2 (grafia "Yesode" no original). Prefixo Chain Effect é skill do mod. |
| 132 | Athena | https://megamitensei.fandom.com/wiki/Pallas_Athena | Megami (maioria); Deity (DDS2) | sim | Nome canônico do demônio é **Pallas Athena**; "Athena" sozinho é a Persona da Aigis. Nome encurtado no mod. Texto do Dx2. |
| 133 | Berserker | https://megamitensei.fandom.com/wiki/Berserker | Brute (maioria); Touki (Devil Survivor); Yoma (Devil Children) | sim | Texto idêntico ao compêndio do Dx2. |
| 143 | Jack The Ripper | https://megamitensei.fandom.com/wiki/Jack_Ripper | Foul | sim | Página canônica **Jack Ripper**; grafado "Jack the Ripper" de SMT4 em diante. Só a capitalização de "The" difere. Texto de SMT4. |
| 150 | Hathor | https://megamitensei.fandom.com/wiki/Hathor | Megami | sim | Texto idêntico ao compêndio do Dx2. |
| 151 | Zhong Kui | https://megamitensei.fandom.com/wiki/Zhong_Kui | Kishin | sim | Texto do Dx2 (a wiki cita o compêndio com o typo "Zhong Hui"; o mod traz "Zhong Kui" corrigido). |
| 153 | Aniel | https://megamitensei.fandom.com/wiki/Aniel | Herald (maioria recente); Divine (SMT1, Devil Survivor); também Haniel/Hanael | parcial | Núcleo bate (anjo da beleza, "grace of God", Vênus/Ishtar, laços de amor), mas o perfil acrescenta líder das Virtues e Principalities, regência de Escorpião e Peixes e ter levado Enoch ao céu — não confirmado nos trechos da wiki, cuja History associa Aniel a Capricórnio e a chief de principalities **ou** virtues. |
| 154 | Dante | https://megamitensei.fandom.com/wiki/Dante | Fiend (SMT3 Nocturne Maniax/HD DLC, Dx2) | sim | **Crossover** Devil May Cry (Capcom): filho de Sparda e Eva, dono da agência Devil May Cry. Modelo emprestado de outra franquia, mas com precedente canônico em SMT. |
| 170 | Lakshmi A | https://megamitensei.fandom.com/wiki/Lakshmi | Megami (Genma nos MT antigos; Deity em DDS) | sim | Canônica: **Lakshmi**, que já existe no SMT5/Vengeance base. Texto de Strange Journey. O sufixo **"A" indica variante alternativa** — suspeita de modelo emprestado/variante, pois a Lakshmi normal já está no jogo base. |
| 176 | Yggdrasil | https://megamitensei.fandom.com/wiki/Yggdrasil | Tree (SJ, SMT4/4A, Dx2); Wood (SMT2, if...) | sim | Freixo/World Tree nórdica, raízes em Jotunheim/Niflheim/Asgard, sobrevive ao Ragnarok. |
| 177 | Lost Name | https://megamitensei.fandom.com/wiki/Pascal e https://megamitensei.fandom.com/wiki/Azure_Demon_Dog:_Lost_Name | Beast (Dx2) | **sem perfil** | É **Pascal**, o cachorro do protagonista do SMT1, adicionado ao Dx2 no evento "Azure Demon Dog: Lost Name" (2023). O profile_en é só `"???"`, embora exista perfil oficial no Dx2 (demônio canino da Aura Gate, sem nome próprio — daí "Lost Name"). |
| 184 | Ganga | https://megamitensei.fandom.com/wiki/Ganga | Dragon (SMT1, NINE, Imagine) | sim | Personificação do Ganges, irmã de Parvati, águas que purificam pecados (grafia "Himilayas" no perfil). |
| 185 | Baal Zebul | https://megamitensei.fandom.com/wiki/Beelzebub | Tyrant | parcial | Baal Zebul é a **forma humana/avatar de Beelzebub**; o texto é o compêndio do Beelzebub (forma mosca, "Lord of the Flies") no SMT5. Mesma entidade, mas perfil descreve a outra forma. Prefixo Chain Effect é skill do mod. Em Nocturne, Baal Zebul evolui para Beelzebub mosca. |
| 186 | Vishnu A | https://megamitensei.fandom.com/wiki/Vishnu | Deity (inclusive SMT5/Vengeance base) | sim | Canônico: **Vishnu**, já presente no jogo base. Texto idêntico ao compêndio do SMT5. Sufixo **"A" = variante alternativa**; suspeita de modelo emprestado. |
| 187 | Krishna | https://megamitensei.fandom.com/wiki/Krishna | Deity | sim | Texto idêntico ao compêndio de SMT4 Apocalypse (8º avatar, flauta, morto por Jara). |
| 196 | Hel | https://megamitensei.fandom.com/wiki/Hel | Reaper (maioria recente); Femme (SMT1 Sega CD) | sim | Filha de Loki e Angrboda, irmã de Fenrir e Jormungandr, reina em Niflheim. |
| 199 | Gemori | https://megamitensei.fandom.com/wiki/Gemori | Fallen (SJ, SMT4/4A, Dx2, NINE, Imagine como Gomory); Yoma (MT2); Tyrant (SMT2, boss PSX) | sim | Texto idêntico ao compêndio do Dx2 (única fêmea dos 72 da Goetia, "Duchess of Poetry"). Nome também grafado Gremory/Gomory/Gemory na franquia e nas fontes. |
| 208 | Flauros Hallel | https://megamitensei.fandom.com/wiki/Flauros | Seraph (Dx2); Hallel (SMT3 Nocturne); Divine (Imagine) | sim | Forma angelical canônica do Fallen Flauros (Nocturne, ao lado de Baal Avatar; jogável no Dx2). Perfil bate: poderes restaurados por Deus, ranqueado Seraph, 64º espírito da Goetia, Great Duke com 36 legiões. |
| 209 | Ose Hallel | https://megamitensei.fandom.com/wiki/Ose | Seraph (Dx2); Hallel (SMT3 Nocturne); Divine (Imagine) | sim | Texto idêntico ao compêndio do Dx2 (restaurado, Seraph, faz crer ser rei/papa por 1h/dia, teoria da forma corrompida de Odin). |
| 210 | Kartikeya | https://megamitensei.fandom.com/wiki/Kartikeya | Fury (SJ, SMT4/4A, Dx2, Devil Summoner/Soul Hackers, NINE); Destroyer (Imagine); Omega (Devil Survivor 2) | sim | Filho de Shiva (e Parvati), aka Skanda/Murugan, monta o pavão Paravani, comanda o exército dos deuses contra os Asura; 6 cabeças/12 braços coerentes com a iconografia (Shadanana). |
| 217 | Cthulhu | https://megamitensei.fandom.com/wiki/Cthulhu | Vile (SMT2, if..., Dx2); boss em Persona 2 Eternal Punishment (PSP) | sim | Texto do compêndio do Dx2. **Crossover literário** (Lovecraft, "Cthulhu Mythos", dorme em R'lyeh sob o Pacífico), mas com precedente canônico antigo na franquia. |
| 218 | Hecate | https://megamitensei.fandom.com/wiki/Hecate | Tyrant (quase tudo, incl. Dx2 e Devil Survivor); Night (Majin Tensei II) | sim | Texto do compêndio de Devil Survivor 2 (mestra das Fúrias, "she who acts from afar", lua, três cabeças: cão, leão e cavalo). |
| 219 | Heqet | https://www.megatenwiki.com/index.php?title=Heqet&oldid=302482 (megatenwiki; busca não retornou Fandom) | Holy (SMT2, if..., SJ, SMT4/4A, Soul Hackers, Dx2); Lady (Giten); Therian/Yoma (MT1/Kyuuyaku) | sim | Texto idêntico ao compêndio do Dx2 (deusa egípcia da água e fertilidade, rã/mulher com cabeça de rã, parteiras "Servants of Heqet"). |
| 220 | Maria A | https://megamitensei.fandom.com/wiki/Maria_(demon) | Megami (Strange Journey Redux, SMT5/Vengeance, Dx2); Kou Sojin/Boss (SMT NINE) | sim | Canônica: **Maria**, já presente no SMT5/Vengeance base. Texto idêntico ao compêndio do SMT5 (figura materna do Cristianismo, Gabriel, Virgem Maria). Sufixo **"A" = variante alternativa**; suspeita de modelo emprestado, como Lakshmi A e Vishnu A. |
| 228 | Izanami | https://megamitensei.fandom.com/wiki/Izanami | Megami (SMT4/4A, Soul Hackers 3DS, Majin Tensei, Dx2) | sim | Texto do compêndio de SMT4/Dx2 ("Mother Earth", ilhas com Izanagi, morreu queimada ao parir Hinokagutsuchi, Yomi, virou Yomotsu-Okami). |

## Resumo

Total auditado: **49 entradas**.

Contagens por categoria de perfil:

- **sim: 44**
- **parcial: 3** (123 Asherah, 153 Aniel, 185 Baal Zebul)
- **trocado: 1** (18 Helel)
- **sem perfil: 1** (177 Lost Name)
- **NÃO VERIFICADO: 0** — todas as 49 têm página/cânone confirmado na wiki.

### Problemáticos

1. **18 Helel — perfil trocado (confirmado).** O profile_en é o compêndio do **Satan** no SMT5: Vengeance, palavra por palavra. Helel é a forma angelical de Lucifer; em Megami Tensei, Satan e Lucifer são entidades distintas e adversárias. É o único erro de lore duro da parte 1.
2. **177 Lost Name — sem perfil.** profile_en é só `"???"`. Existe perfil oficial no Dx2 (é Pascal, o cachorro do protagonista do SMT1). Dá pra preencher a partir do Dx2.
3. **Variantes "A" — 170 Lakshmi A, 186 Vishnu A, 220 Maria A.** Perfis corretos (textos oficiais de Strange Journey/SMT5), mas as três formas normais já existem no SMT5/Vengeance base; o sufixo indica modelo alternativo/emprestado. Conferir visualmente o modelo no jogo.
4. **48 Raidou Kuzunoha — protagonista humano.** Nome canônico é Raidou Kuzunoha **XIV**; é o protagonista de Devil Summoner (humano, com o gato Gouto), não um demônio comum. Perfil correto.
5. **154 Dante — crossover.** Personagem de Devil May Cry (Capcom), raça Fiend; precedente canônico em SMT3 Nocturne Maniax/HD DLC e Dx2. Perfil correto.
6. **217 Cthulhu — crossover literário.** Criação de Lovecraft, raça Vile; canônico na franquia desde SMT2/if... e no Dx2. Perfil correto.
7. **92 Maya — risco de homônimo.** O perfil é o da Maya hindu (Night); existe uma Maya maia (Dragon) com modelo de dragão de duas cabeças. Se o modelo no jogo for o dragão, é modelo trocado — só o perfil não resolve; conferir o modelo.
8. **185 Baal Zebul — parcial.** Nome é da forma humana de Beelzebub, perfil é o do Beelzebub mosca do SMT5. Mesma entidade, formas diferentes.
9. **123 Asherah e 153 Aniel — parcial.** Asherah: texto oficial do Dx2, mas iguala Asherah a Astarte, o que a History da wiki contesta. Aniel: detalhes extras (Virtues/Principalities, Escorpião/Peixes, Enoch) não confirmados na wiki.
10. **Nomes divergentes do canônico (menores):** 132 Athena (canônico: Pallas Athena), 143 Jack The Ripper (canônico: Jack Ripper / "Jack the Ripper"), 48 sem o "XIV", 74 Morrigan (Dx2 grafa Morrighan).

### Padrões gerais

- A maioria dos perfis são cópias literais de compêndios oficiais (principalmente Dx2, SMT4/4A, Strange Journey, SMT5, Persona 5, Devil Survivor) — nesses casos o veredito é "sim" mesmo quando a lore oficial tem conflações (ex.: 10 Vairocana).
- Prefixos "Chain Effect: …" aparecem em 3 Ardha, 91 Botis, 110 Sabaoth, 124 Elohim, 125 Shaddai e 185 Baal Zebul — são descrições de skill do mod embutidas no perfil, não erro de lore; na tradução, tratar como texto de skill.
- Em 5 Mahakala, 10 Vairocana, 18 Helel e 219 Heqet a busca retornou só a megatenwiki.com (wiki nova), sem link do Fandom; os links na tabela são dela.


# Auditoria SMT — Parte 2/6 (mod Demon and Skill Expansion, SMT5V)

Fonte: Megami Tensei Wiki (megamitensei.fandom.com). Onde a busca só retornou a wiki migrada (megatenwiki.com), o link é dela e isso está anotado. Classificação do perfil: sim / parcial / trocado / sem perfil / NÃO VERIFICADO.

| índice | nome no mod | wiki (link) | raça canônica | perfil confere? | observações |
|---|---|---|---|---|---|
| 229 | Guan Yu | [Guan Yu](https://megatenwiki.com/index.php?title=Guan_Yu&direction=next&oldid=407938) (megatenwiki) | Famed (SMT IV/IV Apocalypse); Hero (Dx2, Devil Summoner, Devil Survivor 2) | sim | Também Kanseiteikun (nome em SMT IV). General dos Três Reinos deificado como deus da guerra, leal a Liu Bei — confere. |
| 239 | Bayonetta | [Bayonetta](https://megamitensei.fandom.com/wiki/Bayonetta) | Witch (Dx2, guest) | sim | **Crossover**: protagonista humana de outra franquia, convidada no Dx2. Perfil (caixão no lago, sem memória, caça anjos, Enzo, nome dado por Rodin) confere. Modelo importado/emprestado — evidência forte. |
| 252 | Koga Saburo | [Koga Saburo](https://www.megatenwiki.com/index.php?title=Koga_Saburo&oldid=22276) (megatenwiki, stub) | Dragon (SMT IV) | NÃO VERIFICADO | Página é stub vazio (aberta e conferida: sem Origin/Compendium). A lore do mod (Suwa Engi, serpente, Suwa Daimyojin/Take-Minakata) não pôde ser confirmada na wiki. |
| 253 | Lugh | [Lugh](https://megamitensei.fandom.com/wiki/Lugh) | Deity (Mute em Devil Children; Genma em Majin Tensei II) | sim | Perfil é o compêndio do Dx2. Começa com bloco "Chain Effect: Samildanach" (skill do mod, não lore). |
| 261 | Bai Suzhen | [Bai Suzhen](https://megamitensei.fandom.com/wiki/Bai_Suzhen) | Drake (Dragon em Devil Survivor 2) | sim | Heroína do conto da serpente branca, "White Lady". Começa com "Chain Effect: Surge of Passion". |
| 262 | Ame no Futotama | [Futotama](https://megamitensei.fandom.com/wiki/Futotama) | Enigma | sim | Nome canônico da página: Futotama; "Ame no Futotama" é o nome completo/usado no Dx2. Começa com "Chain Effect: Five Divine Attendants". |
| 263 | Echidna | [Echidna](https://megamitensei.fandom.com/wiki/Echidna) | Vile (varia: Femme, Soshin, Akuma) | sim | Metade mulher/metade serpente, mãe de Cerberus, Hydra, Chimera etc. |
| 276 | Satan A | [Satan](https://megamitensei.fandom.com/wiki/Satan) | Primal (SMT IV Apocalypse, SMT V: Vengeance); varia muito (Herald, Fallen, Tyrant) | sim | **Variante "A"**: nome canônico é Satan, sem sufixo — slot alternativo do mod. Perfil geral confere (adversário, serpente do Éden, Jó). |
| 277 | Asura | [Asura](https://megamitensei.fandom.com/wiki/Asura) | Fury (SMT V/Vengeance, Soul Hackers 2); Tenma/Deity/Vile em jogos antigos | parcial | Descreve os asuras como classe e cita Ahura Mazda/Zoroastrismo; não é o perfil do indivíduo Asura Lord. Também grafado Asura Oh/Lord. |
| 284 | Virtue | [Virtue](https://megamitensei.fandom.com/wiki/Virtue) | Divine (Aerial em Digital Devil Saga) | sim | Quinta ordem dos anjos, "The Shining Ones". Ressalva: a frase da parteira de Eva/Caim não apareceu nos trechos da wiki. |
| 285 | Frost ACE | [Frost Ace](https://megamitensei.fandom.com/wiki/Frost_Ace) | Genma (Yoma em Devil Children) | sim | Grafia canônica: **Frost Ace** (não ACE). Jack Frost de Ice Vest, herói sombrio em busca de vingança. |
| 286 | Murmur | [Murmur](https://megamitensei.fandom.com/wiki/Murmur) | Fallen | sim | Quase literal do compêndio (Goetia, Great Duke of Thrones, armadura azul, grifo, 30+ exércitos). |
| 292 | Rama | [Rama](https://megamitensei.fandom.com/wiki/Rama) | Hero (Devil Summoner, Soul Hackers, Dx2); Famed (SMT IV/IV Apocalypse) | sim | Príncipe de Kosala, 7º avatar de Vishnu, mata Ravana. |
| 293 | Hari-Hara | [Harihara](https://megamitensei.fandom.com/wiki/Harihara) | Onmyo (chefe final de Digital Devil Saga) | sim | Grafia canônica sem hífen: **Harihara**. Não é demônio invocável comum: é o Atma Avatar de Angel e chefe final de DDS — evidência de modelo de chefe emprestado. |
| 294 | Alraune | [Alraune](https://megamitensei.fandom.com/wiki/Alraune) | Wood (Genma nos Megami Tensei antigos) | sim | Espírito/planta alemã, mandrágora, forca, grito ao ser arrancada, "teller of secrets". |
| 306 | Hachiman | [Hachiman](https://megamitensei.fandom.com/wiki/Hachiman) | Deity (Entity em Soul Hackers) | sim | Guardião dos samurais, Usa Shrine, Imperador Ojin. Começa com "Chain Effect: Jingu's Divine Light". |
| 307 | Erlkonig | [Erlkonig](https://megamitensei.fandom.com/wiki/Erlkonig) | Wood | sim | Praticamente literal de Soul Hackers. "Scharzwald" [sic] no mod = Schwarzwald. Grafia mitológica: Erlkönig. |
| 308 | Tam Lin | [Tam Lin](https://megamitensei.fandom.com/wiki/Tam_Lin) | Genma (Fairy em SMT I/IMAGINE) | sim | Cavaleiro feérico escocês, Seelie Court, Carterhaugh, humano raptado. |
| 309 | Yatsufusa | [Yatsufusa](https://megamitensei.fandom.com/wiki/Yatsufusa) | Holy (Devil Summoner, Card Summoner) | sim | Abertura literal da wiki: lobo matou a mãe 7 dias após o nascimento; promessa de Yoshizane Satomi. |
| 320 | Nidhoggr | [Nidhoggr](https://megamitensei.fandom.com/wiki/Nidhoggr) | Drake (Kaijuu/Dragon/Mute em jogos antigos) | sim | Dragão sob Yggdrasil, rival de Hraesvelgr, sobrevive ao Ragnarok. |
| 321 | Anat | [Anat](https://megamitensei.fandom.com/wiki/Anat) | Megami (SMT IV/IV Apocalypse, Devil Summoner, Soul Hackers, Dx2); Lady (NINE), Goddess (IMAGINE), Geist (Strange Journey Redux), Femme (Devil Survivor 2) | sim | Perfil literal do compêndio de Soul Hackers 3DS (irmã/esposa de Baal, Mot, sacrifícios humanos). Raça confirmada abrindo a página. |
| 328 | Angra Mainyu | [Ahriman](https://megamitensei.fandom.com/wiki/Ahriman) | Tyrant (Vile em Majin Tensei II) | sim | Página canônica é **Ahriman**; Angra Mainyu é nome alternativo (usado no Dx2). Dualismo zoroastriano, Azi Dahaka. |
| 329 | Ouroboros | [Ouroboros](https://megamitensei.fandom.com/wiki/Ouroboros) | Snake | sim | Serpente que morde a própria cauda, eternidade/morte e renascimento. |
| 338 | Kangiten | [Kangiten](https://megamitensei.fandom.com/wiki/Kangiten) | Enigma (Genma em Devil Survivor 2) | sim | Forma budista japonesa de Ganesha, casal abraçado com cabeças de elefante. |
| 339 | Tezcatlipoca | [Tezcatlipoca](https://megamitensei.fandom.com/wiki/Tezcatlipoca) | Vile (Zealot em Strange Journey e SMT IV/IV Apocalypse) | sim | Deus criador asteca, "smoking mirror", primeiro sol derrubado por Quetzalcoatl. |
| 340 | Alice A | [Alice](https://megamitensei.fandom.com/wiki/Alice?so=search) | Fiend (Undead em SMT IV/IV Apocalypse) | sim | **Variante "A"**: canônico é Alice. Perfil praticamente literal do SMT V. |
| 347 | Tokisada | [Tokisada](https://megamitensei.fandom.com/wiki/Tokisada) | Famed (SMT IV/IV Apocalypse); Hero (Dx2) | sim | Amakusa Shiro Tokisada, Rebelião de Shimabara, Hara Castle. Humano histórico já canonizado como demônio. |
| 348 | Qitian Dasheng | [Qitian Dasheng](https://mail.megatenwiki.com/index.php?title=Qitian_Dasheng&oldid=294694) (megatenwiki) | Fury (Genma/Omega/Tenma em jogos específicos) | sim | = Wu Kong / Seiten Taisei (o próprio perfil começa "Seiten Taisei also known as Sun Wu Kong"). Pedra na Montanha das Flores e Frutas, Journey to the West. |
| 349 | Mitra-Buddha | [Maitreya](https://megamitensei.fandom.com/wiki/Maitreya) | Fury (como Mitra-Buddha, SMT IV Apocalypse/Dx2); Maitreya base é Deity | sim | Forma renascida de Maitreya com atributos do Mitra persa. **Vigiar**: existe o demônio Mitra separado em SMT V (deus persa dos contratos); se o modelo for esse, há desencontro modelo/perfil — não provado pelos trechos. |
| 364 | Tao | [Tao Isonokami](https://megamitensei.fandom.com/wiki/Tao_Isonokami) | Human (personagem); Panagia (demônio, SMT V/Vengeance) | sim | Perfil literal do lore de Panagia Tao. **Personagem humana da história principal** — modelo de personagem reaproveitado. |
| 367 | Yoko | [Yoko Hiromine](https://megamitensei.fandom.com/wiki/Yoko_Hiromine) | Human (personagem); Panagia (SMT V: Vengeance) | sim | Perfil literal de Panagia Yoko (selada em Shakan, liberada por Lilith/Qadištu). **Personagem humana/deusa da história de Vengeance.** |
| 389 | Susano-o | [Susano-o](https://megamitensei.fandom.com/wiki/Susano-o) | Fury (Kishin nos Megami Tensei antigos) | parcial | Acerta banimento, Orochi, Kushinada, Kusanagi; mas diz "Born to Izanagi and Izanami" — no Kojiki ele nasce do nariz de Izanagi após Yomi. Em SMT V/Vengeance, Susano-o é a identidade verdadeira de **Aogami**, não demônio separado — evidência de modelo reaproveitado. |
| 398 | Apsu | [Apsu](https://megamitensei.fandom.com/wiki/Apsu) | Deity (SMT IV/IV Apocalypse/Dx2); Godly (Soul Hackers) | sim | Abismo primordial de água doce, mistura-se a Tiamat e gera deuses. |
| 399 | Wonder | [Nagisa Kamisiro](https://megamitensei.fandom.com/wiki/Nagisa_Kamisiro) | nenhuma (personagem humano) | sem perfil | **Protagonista humano de Persona 5: The Phantom X** (Wonder = codinome). Perfil é só "A young student from another world." — genérico, idêntico ao de Ren/Makoto. Modelo emprestado/crossover. |
| 419 | Ren Amamiya | [Ren Amamiya](https://www.megatenwiki.com/index.php?title=Ren_Amamiya&diff=prev&oldid=192706) (megatenwiki) | nenhuma (personagem humano) | sem perfil | **Protagonista humano de Persona 5** (Joker). Mesmo perfil genérico de uma frase. Modelo emprestado/crossover. |
| 420 | Izanagi | [Izanagi](https://megamitensei.fandom.com/wiki/Izanagi) | nenhuma como demônio SMT invocável; Fool Arcana (Persona 4 etc.), personagem menor/cameo em MT II e SMT III | sim | Perfil confere com a seção History da wiki (criação com Izanami, morte de Hi-no-Kagutsuchi, Yomi, 1000 vs 1500). Mas na série ele é Persona/personagem, não demônio de raça — provável modelo da Persona de Persona 4. |
| 429 | Makoto Yuki | [Makoto Yuki](https://megamitensei.fandom.com/wiki/Makoto_Yuki) | nenhuma (personagem humano) | sem perfil | **Protagonista humano de Persona 3**, estudante transferido para Gekkoukan. Mesmo perfil genérico de uma frase. Modelo emprestado/crossover. |
| 497 | Harpy | [Harpy](https://megamitensei.fandom.com/wiki/Harpy) | Flight (dominante; Femme/Fairy nos Megami Tensei, Avian em Majin Tensei — raça Flight não existe em SMT V, membros vão para Avian) | sim | Espíritos do vento gregos, corpo de ave/cabeça de mulher, deusas de Creta, irmãs Aello/Ocypete/Celaeno — confere com a wiki (páginas das irmãs). |
| 498 | Lailah | [Lailah](https://megamitensei.fandom.com/wiki/Lailah) | Herald (SMT IV/IV Apocalypse, Dx2, Devil Summoner); Divine (Devil Survivor 1/2) | sim | Perfil literal do compêndio: anjo da concepção, intermediária entre grávidas e Deus. |
| 499 | Dantalion | [Dantalion](https://megamitensei.fandom.com/wiki/Dantalion) | Fallen | sim | Perfil literal de Strange Journey/IV Apocalypse. Nota: em SMT IV/IV Apocalypse o nome localizado é **Dantalian**; Dantalion é a grafia da Goetia/Giten. |
| 541 | Nyx | [Nyx](https://megamitensei.fandom.com/wiki/Nyx) | Night (Nocturne no IMAGINE; chefe final em Persona 3) | sim | Deusa primordial da noite, filha do Caos, mãe de Aether/Hemera/Thanatos/Moirae. Começa com "Chain Effect: Wearer of Darkness". |
| 542 | Oumitsunu | [Kunitsu](https://megamitensei.fandom.com/wiki/Kunitsu) (sem página própria nos resultados; citado nas listas) | Kunitsu (SMT IV/IV Apocalypse); Jirae (Devil Summoner), Volt Order (Raidou), Touki (Devil Survivor 2 RB) | sim | Gigante do Izumo-no-kuni Fudoki, Kuni-biki puxando terra de Silla — confere (comentário do Raidou). A parte dos Daidarabocchi não apareceu nos trechos da wiki. Remaster de Raidou grafa "Omitsunu". |
| 543 | Kama | [Kama](https://megamitensei.fandom.com/wiki/Kama) | Enigma (Genma em Devil Survivor 2; Deity em Giten) | sim | Deus hindu do desejo, jovem bonito sobre um papagaio, flechas de flores, queimado pelo terceiro olho de Shiva. |
| 544 | Kingu | [Kingu](https://megamitensei.fandom.com/wiki/Kingu) | Drake (Evil Dragon no IMAGINE; Snake/Dragon em jogos antigos) | sim | Perfil literal de Strange Journey: filho e segundo consorte de Tiamat, morto por Marduk, humanidade do seu sangue. |
| 545 | Illuyanka | [Illuyanka](https://megamitensei.fandom.com/wiki/Illuyanka) | Dragon | sim | Dragão-serpente hitita que reinava nos mares e venceu o deus da tempestade (roubou olhos/coração) — confere. |
| 546 | Vohu Manah | [Vohu Manah](https://megamitensei.fandom.com/wiki/Vohu_Manah) | Divine (Devil Children); na prática só Persona (Judgement/Councillor) | sim | Perfil é o compêndio de Persona 1: Amesha Spenta, senhor dos animais, transmite a vontade de Ahura Mazda, registra ações humanas 3x ao dia. |
| 547 | Indra | [Indra](https://megamitensei.fandom.com/wiki/Indra) | Deity (Boss/God em Devil Children; Atma Avatar em DDS2) | sim | Deus do trovão do Rig Veda, lutou com Vritra, virou Sakra/Taishakuten no budismo, Lokapala do Leste. Typo no mod: "Buddism". |
| 548 | Odin A | [Odin](https://megamitensei.fandom.com/wiki/Odin) | Deity (inclusive SMT V/Vengeance, onde já é demônio do jogo base) | sim | **Variante "A"**: canônico é Odin, já presente no SMT5V base — slot alternativo do mod. Perfil confere (Sleipnir, Gungnir, Draupnir, olho pelo Poço da Sabedoria, Valhalla). |
| 549 | Taishakuten | [Indra](https://megamitensei.fandom.com/wiki/Indra) (sem página própria; Taishakuten é o nome budista/japonês de Indra/Sakra) | sem raça própria verificada (Indra = Deity) | parcial | **Perfil duplicado**: texto idêntico ao do índice 547 (Indra), descrevendo Indra e só mencionando Taishakuten de passagem. Não há lore própria da forma budista (líder dos Quatro Reis Celestiais) além do que a página do Indra diz. Suspeita de perfil copiado/modelo reaproveitado do Indra. |

## Resumo

- **Total: 49 entradas.**
- **Perfil confere — sim: 42** · parcial: 3 (277 Asura, 389 Susano-o, 549 Taishakuten) · trocado: 0 · sem perfil: 3 (399 Wonder, 419 Ren Amamiya, 429 Makoto Yuki) · NÃO VERIFICADO: 1 (252 Koga Saburo, página stub).
- **Variantes "A" (slot alternativo, nome não canônico): 3** — 276 Satan A, 340 Alice A, 548 Odin A. Odin ainda por cima já existe no jogo base.
- **Crossover / protagonista humano de outra franquia: 4** — 239 Bayonetta (Witch no Dx2), 399 Wonder, 419 Ren Amamiya, 429 Makoto Yuki (os três últimos com o mesmo perfil genérico de uma frase, sem raça de demônio).
- **Personagem da história principal usado como demônio: 2** — 364 Tao e 367 Yoko (ambos Panagia; perfil literal do jogo).
- **Modelo de chefe/personagem/Persona reaproveitado (evidência):** 293 Harihara (chefe final de DDS, raça Onmyo), 389 Susano-o (identidade de Aogami em SMT V), 420 Izanagi (só Persona/personagem menor, sem raça de demônio SMT), 546 Vohu Manah (só Persona/Devil Children).
- **Perfil duplicado:** 549 Taishakuten = texto idêntico ao 547 Indra; Taishakuten não tem página nem raça próprias na wiki.
- **A vigiar:** 349 Mitra-Buddha — perfil é da forma de Maitreya (SMT IV Apocalypse); se o modelo for o Mitra de SMT V, há desencontro (não provado).
- **Grafias/nomes a anotar:** Frost ACE → Frost Ace; Hari-Hara → Harihara; Ame no Futotama = Futotama; Angra Mainyu = Ahriman; Qitian Dasheng = Wu Kong/Seiten Taisei; Dantalion vs Dantalian (SMT IV); "Scharzwald" [sic] e "Buddism" [sic] nos perfis.
- **Padrão Chain Effect:** 5 perfis começam com descrição de skill do mod antes da lore (253 Lugh, 261 Bai Suzhen, 262 Ame no Futotama, 306 Hachiman, 541 Nyx) — não invalida a lore, mas mistura skill com perfil.
- **Fontes:** maioria megamitensei.fandom.com; 4 entradas só retornaram a wiki migrada megatenwiki.com (229 Guan Yu, 252 Koga Saburo, 348 Qitian Dasheng, 419 Ren Amamiya). Páginas abertas e conferidas diretamente: Koga Saburo (stub), Anat (raça Megami + perfil literal), Izanagi (sem raça SMT).


# Auditoria SMT — Parte 3/6

Fonte dos perfis: `parte3.json` (49 entradas do mod Demon and Skill Expansion, SMT5V). Verificação na Megami Tensei Wiki (megamitensei.fandom.com) via busca/abertura de páginas.

Critérios: **sim** = lore do `profile_en` confere com a wiki (mesmo quando é texto de compêndio de outro jogo da série); **parcial** = lore principal confere, mas há acréscimo do mod (ex.: bloco "Chain Effect:"), texto genérico/mínimo demais, ou afirmações extras não confirmadas na página da wiki; **trocado** = perfil de outra entidade; **sem perfil** = `profile_en: null`. Suspeita de modelo trocado/emprestado só é apontada com evidência; o sufixo " A" nos nomes do mod não faz parte do nome canônico na wiki e, sozinho, não é evidência de troca de modelo.

| índice | nome no mod | wiki (link) | raça canônica | perfil confere? | observações |
|---|---|---|---|---|---|
| 783 | Marici | [Marici](https://megamitensei.fandom.com/wiki/Marici) | Kishin | sem perfil | Também Marishiten. DLC em SMT V: Vengeance segundo a wiki. `profile_en: null`. |
| 787 | Masakado A | [Masakado](https://megamitensei.fandom.com/wiki/Masakado#Masakado.27s_Shadow) | Wargod (SMT V: Vengeance); Fury (SMT IV) | sim | Perfil é praticamente o texto de SMT V: Vengeance sobre Taira no Masakado. "A" não é canônico. Também General/Hero/Zealot em outros jogos. |
| 788 | Barbatos | [Barbatos](https://megamitensei.fandom.com/wiki/Barbatos) | Fallen | sim | Ars Goetia, Earl/Duke, ex-Virtue, tesouros e vozes de animais conferem. Typo no mod: "the the". |
| 789 | Hagen | [Hagen](https://megamitensei.fandom.com/wiki/Hagen) | Famed | sim | Vassalo de Gunther, matou Siegfried no ponto fraco, decapitado por Kriemhild. General/Hero em outros jogos. |
| 790 | Osiris | [Osiris](https://megamitensei.fandom.com/wiki/Osiris) | Deity | sim | Filho de Geb e Nut, irmão/marido de Isis, morto por Seth/Set, rei do submundo. |
| 791 | Peri | [Peri](https://megamitensei.fandom.com/wiki/Peri) | Nymph | sim | Espíritos/fadas persas de asas brancas de pomba. Yoma em jogos antigos. |
| 792 | Pele | [Pele](https://megamitensei.fandom.com/wiki/Pele) | Lady | sim | Bate com o texto de Liberation Dx2 citado na wiki: vulcão, fogo, raios, dança, Kilauea. |
| 793 | Ravana | [Ravana](https://megamitensei.fandom.com/wiki/Ravana) | Tenma | sim | Rei dos Rakshasas, dez cabeças, vinte braços, derrotado por Rama (avatar de Vishnu). |
| 794 | Brahma | [Brahma](https://megamitensei.fandom.com/wiki/Brahma) | Deity | sim | Criador, Trimurti com Vishnu e Shiva, nascido do lótus de Vishnu. Não confundir com Brahman (entidade/página distinta). |
| 795 | Medusa | [Medusa (demon)](https://megamitensei.fandom.com/wiki/Medusa_(demon)) | Femme | sim | Górgona grega: serpentes, petrificação, decapitada por Perseu. Alerta histórico: as Medusa de SMT II são robôs (Machine) sem relação com a Górgona; o perfil do mod é o da Górgona — sem evidência de modelo trocado no mod. |
| 796 | Durga | [Durga](https://megamitensei.fandom.com/wiki/Durga) | Lady | sim | Forma feroz de Parvati/Devi, dez braços, leão/tigre, armas e lótus. |
| 797 | Huang Di | [Huang Di](https://megamitensei.fandom.com/wiki/Huang_Di) | Famed | sim | Imperador Amarelo, também Koutei/Xuan Yuan, fundador civilizacional. Hero em Soul Hackers. |
| 798 | Pan-Gu | [Pan-Gu](https://megamitensei.fandom.com/wiki/Pan-Gu) | NÃO VERIFICADO (sem raça de demônio; final boss de Maken X/Maken Shao) | sim | Perfil bate com o texto de Maken X citado na wiki (criador chinês, corpo virando fenômenos naturais). Página existe, mas sem raça SMT clássica. |
| 799 | Lanling Wang | [Lanling Wang](https://megamitensei.fandom.com/wiki/Lanling_Wang) | Famed | sim | Também Raryou-oh; general de Northern Qi, máscara por ser bonito demais, 500 cavaleiros, ópera/Gagaku. General em Soul Hackers. |
| 800 | Beiji-Weng | [Hokuto Seikun](https://megamitensei.fandom.com/wiki/Hokuto_Seikun) | Fury | sim | Página canônica é Hokuto Seikun, também Beiji Weng/Beiji-Weng (Beidou Xingjun em Nocturne HD). Deificação taoista da Ursa Maior, morte e julgamento. |
| 865 | Garuda A | [Garuda](https://megamitensei.fandom.com/wiki/Garuda) | Avian | sim | Homem-pássaro divino, inimigo dos Nagas, montaria de Vishnu em troca de imortalidade. Avatar em jogos antigos. "A" não canônico. |
| 872 | Kali A | [Kali](https://megamitensei.fandom.com/wiki/Kali) | Femme (Lady em vários antigos) | parcial | Lore confere ("Black One", outra face de Parvati, Durga invocando Kali contra Asuras). Parcial só pelo bloco "Chain Effect: Goddess of Madness" do mod antes da lore. "A" não canônico. |
| 894 | Tiamat | [Tiamat](https://megamitensei.fandom.com/wiki/Tiamat) | Drake (Dragon/Godly/Wilder/Kaijuu em jogos antigos) | parcial | Lore babilônica confere (mar/caos primordial, Apsu, 11 monstros, Marduk, corpo usado na criação). Porém o perfil termina com nota do mod: "A freak accident at the Summoning Portal caused these demons ith a different appearance to appear." — evidência textual explícita de aparência alternativa/emprestada (aparentemente intencional), com typo "ith". |
| 933 | Quetzalcoatl A | [Quetzalcoatl](https://megamitensei.fandom.com/wiki/Quetzalcoatl) | Dragon | sim | Serpente Emplumada asteca, sol/vento/Vênus/criador. "A" não canônico. |
| 940 | Shiva | [Shiva](https://megamitensei.fandom.com/wiki/Shiva) | Fury | sim | Destruição/criação, terceiro olho, trishula/tridente. |
| 941 | Vishnu | [Vishnu](https://megamitensei.fandom.com/wiki/Vishnu) | Deity | sim | Bate com a lore de SMT V citada na wiki: Trimurti, protetor, avatar em tempos de perigo. |
| 942 | Pixie A | [Pixie](https://megamitensei.fandom.com/wiki/Pixie) | Fairy | sem perfil | `profile_en: null`. "A" não canônico. |
| 945 | Metatron | [Metatron](https://megamitensei.fandom.com/wiki/Metatron) | Herald | parcial | Lore confere (anjo importante/misterioso, escriba e advogado do céu). Parcial pelo bloco "Chain Effect: Sinister Malice" do mod. Seraph em alguns contextos. |
| 949 | Elizabeth | [Elizabeth](https://megamitensei.fandom.com/wiki/Elizabeth) | sem raça de demônio (atendente da Velvet Room, Persona 3) | parcial | Perfil factual (assistente de Igor), mas genérico e idêntico ao de Margaret; não distingue jogo/personagem. |
| 950 | Margaret | [Margaret](https://megamitensei.fandom.com/wiki/Margaret) | sem raça de demônio (atendente da Velvet Room, Persona 4) | parcial | Perfil factual (assistente de Igor, irmã mais velha de Elizabeth), mas genérico e idêntico ao de Elizabeth. |
| 951 | Hinokagutsuchi | [Hinokagutsuchi (demon)](https://megamitensei.fandom.com/wiki/Hinokagutsuchi_(demon)) | Kishin (Amatsu em SMT II/NINE) | sim | Deus do fogo, filho de Izanagi/Izanami, morte da mãe, decapitado, corpo/sangue gerando deuses. Também Kagutsuchi/Homusubi. |
| 952 | Surt A | [Surt](https://megamitensei.fandom.com/wiki/Surt) | Tyrant | sim | Gigante de fogo nórdico (Surtr), Muspelheim, Laevateinn, Ragnarok. "A" não canônico. |
| 953 | Diana | [Diana (Roman)](https://megamitensei.fandom.com/wiki/Diana_(Roman)) | Lady | sim | Bate com Strange Journey: deusa romana da caça, equivalente a Artemis, cervo, fertilidade, virgindade, Rainha das Bruxas. Evidência histórica de modelo emprestado na série (modelo de Artemis é o de Diana em um jogo, segundo a wiki); sem evidência de troca no mod. |
| 954 | Cu Chulainn A | [Cu Chulainn](https://megamitensei.fandom.com/wiki/Cu_Chulainn) | Genma | parcial | Lore confere (filho de Lugh, Gae Bolg/Gáe Bulg, maldição de Morrigan/morte impalado na própria lança). Parcial pelo bloco "Chain Effect: Culann's Hound" do mod. "A" não canônico. |
| 955 | Chaos Hero | [Chaos Hero](https://megamitensei.fandom.com/wiki/Chaos_Hero) | sem raça única (personagem jogável de SMT I; Meta como boss, Fiend/Guardian em if..., ?? em Dx2) | parcial | Perfil é só "Chaos Hero from Shin Megami Tensei." Factual, mas mínimo. |
| 956 | The Hero | [Protagonist (Shin Megami Tensei)](https://megamitensei.fandom.com/wiki/Protagonist_(Shin_Megami_Tensei)) | sem raça única (protagonista de SMT I; Fiend/Guardian em if..., Human em DLC de SMT IV Apocalypse, ?? em Dx2) | parcial | Nome canônico da página é Protagonist (Shin Megami Tensei), não "The Hero". Perfil mínimo: "Main Character of Shin Megami Tensei." |
| 957 | Heroine | [Heroine (Shin Megami Tensei)](https://megamitensei.fandom.com/wiki/Heroine_(Shin_Megami_Tensei)) | NÃO VERIFICADO (personagem de SMT I, sem raça única confirmada) | sim | Perfil bate quase literalmente com a wiki: líder da Resistência contra Gotou, teleporta heróis ao Diamond Realm, morre no Great Cataclysm, reencarna sem memória exceto a ligação com o protagonista. |
| 958 | Pendragon | [Pendragon](https://megamitensei.fandom.com/wiki/Pendragon) | Snake | sim | Rei dos dragões, Uther/Arthur, cometas, autoridade real, brasões. Evidência histórica: em SMT I era palette swap de Fafnir; não prova troca no mod. |
| 959 | Rahab | [Rahab](https://megamitensei.fandom.com/wiki/Rahab) | Dragon | parcial | Núcleo confere (monstro marinho judaico, "demonic angel of the sea", arrogância/tumulto, abismo primordial, Mar Vermelho). Afirmações extras do perfil não confirmadas na página: partido em céu/mar, anjo guardião do Egito e "primeiro monstro nascido de Abzu e Tiamat". Grafia Rahabh em SMT II. |
| 960 | Lucifuge | [Lucifuge](https://megamitensei.fandom.com/wiki/Lucifuge) | Tyrant | sim | Lucifuge Rofocale, "foge da luz", contrapartida/servo de Lucifer, Baal/Agares/Marbas subordinados. |
| 961 | Longinus | [Longinus (demon)](https://megamitensei.fandom.com/wiki/Longinus_(demon)) | General | sim | Soldado romano que perfurou Jesus, sangue curou a cegueira, conversão/canonização, lança como relíquia. |
| 962 | Amaterasu | [Amaterasu](https://megamitensei.fandom.com/wiki/Amaterasu) | Megami (Amatsu em SMT IV; Deity em Dx2) | sim | Deusa do sol, Takamagahara, irmã de Susano-o. |
| 963 | Samyaza | [Shemyaza](https://megamitensei.fandom.com/wiki/Shemyaza) | Tyrant | sem perfil | Página canônica é Shemyaza; Samyaza é a grafia de SMT IV/Apocalypse/Dx2. Anjo caído líder dos Grigori. `profile_en: null`. |
| 964 | Hathor A | [Hathor](https://megamitensei.fandom.com/wiki/Hathor) | Megami | sim | Bate com Dx2: fertilidade, amor, maternidade, alegria, guardiã das minas, sete formas, vaca com disco solar. "A" não canônico. |
| 965 | Master Therion | [Master Therion](https://megamitensei.fandom.com/wiki/Master_Therion) | Yoma | sim | Bate com SMT IV: nome usado por Aleister Crowley, besta do Apocalipse, sete cabeças/dez chifres, 666. |
| 966 | Agni | [Agni](https://megamitensei.fandom.com/wiki/Agni) | Tenma | sim | Deus do fogo hindu/budista, Rigveda, fumaça levando oferendas, intermediário entre deuses e humanos. |
| 967 | Nyarlathotep | [Nyarlathotep](https://megamitensei.fandom.com/wiki/Nyarlathotep) | Vile | sim | Bate com Devil Survivor: Cthulhu Mythos, Crawling Chaos, proxy de Azathoth, Haunter of the Dark. Typo no mod: "non intelligence" (por "no intelligence"). |
| 968 | Hastur | [Hastur](https://megamitensei.fandom.com/wiki/Hastur) | sem raça de demônio confirmada (Persona: Tower em Persona 2 EP, Star em Persona 5 Royal) | sim | Bate com Persona 2 EP: "The Unspeakable", Celaeno/Hyades, escamas negras, braços sem ossos, cabeça de peixe, possessão, voo espacial, meio-irmão de Cthulhu. |
| 969 | Byakhee | [Byakhee](https://megamitensei.fandom.com/wiki/Byakhee) | sem raça de demônio confirmada (Persona: Devil em Persona 2 EP como Biyarky, Moon em Persona 5 Royal) | sim | Bate com Persona 2 EP: servos de Hastur, pedra mágica/canto, transporte espacial, hidromel dourado contra o vácuo. |
| 970 | Old Ones | [Old One (demon)](https://megamitensei.fandom.com/wiki/Old_One_(demon)) | Foul | parcial | Página canônica singular Old One; Old Ones é a grafia de Liberation Dx2. A wiki confirma a ligação com Elder Things/Old Ones de Lovecraft, mas os detalhes do perfil (sem sexo, esporos, civilização global, guerras/frio, hibernação) não constam na página. Typo no mod: "Cthulu". |
| 971 | Iron Maiden | [Iron Maiden](https://megamitensei.fandom.com/wiki/Iron_Maiden) | Machine | parcial | Wiki confirma demônio/objeto e dispositivo de tortura supostamente medieval, ressalvando que não há relato anterior a 1793. O perfil usa "alleged", mas detalha Maria/correntes/espinhos sem confirmação na página. |
| 972 | Sphinx | [Sphinx](https://megamitensei.fandom.com/wiki/Sphinx) | Holy (Avatar antigo) | sim | Mulher/leão/asas, Hera, Tebas, enigma, Oedipus, suicídio, ligação egípcia ao sol. |
| 973 | Apis | [Apis](https://megamitensei.fandom.com/wiki/Apis) | Holy (Avatar em Devil Survivor 2) | sim | Touro de Ptah, Memphis, vaca + raio de luz, 29 marcas, diamante na testa, águia nas costas. Typos no mod: "Ptah,the" e "Memephis". |
| 974 | Otohime | [Otohime](https://megamitensei.fandom.com/wiki/Otohime) | Snake | parcial | Lore confere integralmente com a wiki: Toyotama-hime, filha de Ryuujin, casou com Hoori, filho que gerou o Imperador Jimmu, virou dragão/jacaré após o parto e voou. Parcial só pelo bloco "Chain Effect: Princess of the Dragon Palace" do mod. Dragon em Giten/DemiKids (Neptina). |

## Resumo

- Total auditado: **49**
- **sim: 34**
- **parcial: 12** — 872 Kali A, 894 Tiamat, 945 Metatron, 949 Elizabeth, 950 Margaret, 954 Cu Chulainn A, 955 Chaos Hero, 956 The Hero, 959 Rahab, 970 Old Ones, 971 Iron Maiden, 974 Otohime
- **trocado: 0** — nenhum perfil é de outra entidade.
- **sem perfil: 3** — 783 Marici, 942 Pixie A, 963 Samyaza
- Raça NÃO VERIFICADA/sem raça de demônio clássica: 798 Pan-Gu, 949 Elizabeth, 950 Margaret, 955 Chaos Hero, 956 The Hero, 957 Heroine, 968 Hastur, 969 Byakhee.

### Problemáticos

1. **Sem perfil (3):** 783 Marici, 942 Pixie A, 963 Samyaza — `profile_en: null`.
2. **"Chain Effect:" do mod prependido à lore (4):** 872 Kali A, 945 Metatron, 954 Cu Chulainn A, 974 Otohime. A lore em si confere; o bloco é mecânica do mod.
3. **Aparência alternativa explícita (1):** 894 Tiamat — o próprio perfil diz que um acidente no Summoning Portal fez "demons ith a different appearance" aparecerem. É a única evidência interna de modelo/aparência emprestada; parece intencional do mod. Typo "ith".
4. **Perfis genéricos/idênticos ou mínimos (4):** 949 Elizabeth e 950 Margaret têm o mesmo texto genérico de atendente da Velvet Room; 955 Chaos Hero e 956 The Hero têm uma frase só.
5. **Afirmações extras não confirmadas na wiki (3):** 959 Rahab (céu/mar, guardião do Egito, filho de Abzu e Tiamat), 970 Old Ones (detalhes dos Elder Things), 971 Iron Maiden (Maria/correntes/espinhos; historicidade ressalvada pela wiki).
6. **Grafia/página canônica diferente do mod:** 800 Beiji-Weng → Hokuto Seikun; 953 Diana → Diana (Roman); 956 The Hero → Protagonist (Shin Megami Tensei); 957 Heroine → Heroine (Shin Megami Tensei); 961 Longinus → Longinus (demon); 963 Samyaza → página Shemyaza (Samyaza é grafia de SMT IV/Dx2); 970 Old Ones → Old One (demon) (Old Ones em Dx2). Sufixo " A" não canônico em: Masakado A, Garuda A, Kali A, Quetzalcoatl A, Pixie A, Surt A, Cu Chulainn A, Hathor A.
7. **Modelo trocado/emprestado:** nenhum caso confirmado no mod. Evidências históricas na série, sem provar troca no mod: Diana/Artemis (modelo de Artemis é o de Diana em um jogo), Pendragon (palette swap de Fafnir em SMT I), Medusa de SMT II (robô Machine, enquanto o perfil do mod é o da Górgona grega).
8. **Typos no `profile_en`:** Barbatos "the the"; Tiamat "ith"; Nyarlathotep "non intelligence"; Old Ones "Cthulu"; Apis "Ptah,the" e "Memephis".


# Auditoria SMT — Parte 4/6 (índices 975–1026)

Fonte: Megami Tensei Wiki (megamitensei.fandom.com), via busca nas páginas de cada demônio/personagem.
Critérios: existência/canon e grafia; raça canônica principal (a mais recorrente/recente; variações relevantes anotadas);
`profile_en` × lore (sim / parcial / trocado / sem perfil). Modelo trocado/emprestado só é afirmado com evidência —
nesta parte, nenhuma evidência de modelo trocado/emprestado foi encontrada nas páginas consultadas; as duplicatas
com sufixo "A" são variantes do mod (ver observações).

| índice | nome | wiki (link) | raça canônica | perfil confere? | observações |
|---|---|---|---|---|---|
| 975 | Lucifer Frost | [Lucifer Frost](https://megamitensei.fandom.com/wiki/Lucifer_Frost) | Tyrant (Devil Survivor 2 Record Breaker; Herald em Soul Hackers 3DS) | sim | Perfil é o texto do DS2RB ("Lucifer Wannabe Frost", Jack Frost exilado que imita Lucifer). |
| 976 | Yama | [Yama](https://megamitensei.fandom.com/wiki/Yama) | Tenma (SMT I, Dx2; Fury em Soul Hackers; Deity em Devil Survivor) | sim | Deus hindu do inferno = Rei Enma no budismo; primeiro humano/mortal que morre e vira juiz dos mortos — confirmado na wiki (inclusive compêndios citados). |
| 977 | Law Hero | [Law Hero](https://megamitensei.fandom.com/wiki/Law_Hero) | Personagem jogável de SMT I (Meta como boss nas rotas Chaos/Neutral; Fiend como Guardian em if...; sem raça de demônio) | parcial | Canon, grafia ok, mas o perfil é só "Law Hero from Shin Megami Tensei", sem lore nenhuma. |
| 978 | Thor A | [Thor](https://megamitensei.fandom.com/wiki/Thor) | Kishin (Deity em alguns jogos antigos) | sim | Deus nórdico do trovão, Mjolnir, Jormungandr/Ragnarok. Sufixo "A" não é canon: duplicata/variante do mod de demônio já nativo do SMT5. |
| 979 | Shiva A | [Shiva](https://megamitensei.fandom.com/wiki/Shiva) | Fury | sim | Destruição/criação, trishula, terceiro olho. Sufixo "A" não é canon: duplicata/variante de nativo do SMT5. |
| 980 | Moloch A | [Moloch](https://megamitensei.fandom.com/wiki/Moloch) | Tyrant | sim | Deus cananeu do fogo, estátua de bronze, sacrifício de crianças, citado na Bíblia; perfil próximo ao de Strange Journey. Sufixo "A" é variante do mod. |
| 981 | Triglav | [Triglav](https://megamitensei.fandom.com/wiki/Triglav) | Fury (Tenma em Majin Tensei II) | sim | Perfil reproduz a lore da wiki (tríade eslava, cavalo preto × Sventovit, Svarog/Perun/Dajbog etc.). |
| 983 | Ophanim | [Ophanim](https://megamitensei.fandom.com/wiki/Ophanim) | Herald | sim | Perfil é o compêndio de Persona Q citado na wiki. Ressalva: a descrição (rostos de leão, boi, águia e jovem diante de Ezequiel) é a dos querubins/seres viventes, não a dos Ophanim-rodas; a própria wiki registra que o design de SMT II segue a descrição do querubim — é texto canônico da Atlus, não erro do mod. |
| 984 | Tao Tie | [Tao Tie](https://megamitensei.fandom.com/wiki/Tao_Tie) | Vile | sim | Apetite insaciável, ganância/gula; um dos Quatro Fiends (Si-xiong). Grafia moderna canônica: **Taotie** (renomeado no HD Remaster de Nocturne); "Tao Tie" é grafia antiga válida. |
| 985 | Tadano Hitonari | [Protagonist (Strange Journey)](https://megamitensei.fandom.com/wiki/Protagonist_(Strange_Journey)) | Protagonista de Strange Journey (sem raça de demônio) | sem perfil | `profile_en` é só "???". Nome é o nome promocional japonês do protagonista (trocadilho "tada no hito nari"). |
| 986 | Demonee-Ho | [Demonee-Ho](https://megamitensei.fandom.com/wiki/Demonee-Ho) | Fairy | sim | Jack Frost de mini-Demonica/armadura, operações no mundo todo, 100% de sucesso; perfil próximo ao de SMT IV. |
| 987 | Shekinah | [Shekinah](https://megamitensei.fandom.com/wiki/Shekinah) | Root (boss final verdadeiro de Strange Journey Redux, forma dos Três Reis Magos) | sim | Contraparte feminina de Deus, presença divina, ligação com a Great Will. |
| 988 | Ym | [Ym](https://megamitensei.fandom.com/wiki/Ym) | Drake (Dragon em Devil Survivor) | sim | Perfil é o texto de DS2 (dragão semita, inimigo de Baal, semelhança com Tiamat). Também grafado Yam/Yamm. |
| 989 | Orcus | [Orcus](https://megamitensei.fandom.com/wiki/Orcus) | Reaper (Vile nos jogos antigos e em Devil Survivor) | sim | Deus romano do submundo, retrato gigante em murais/tumbas, associado depois a Pluto/Dis Pater. |
| 990 | Okiku-Mushi | [Okiku-Mushi](https://megamitensei.fandom.com/wiki/Okiku-Mushi) | Vermin | sim | Demônio inseto, mulher de mãos amarradas, ódio da Okiku executada injustamente; distinto da Okiku do Bancho Sarayashiki. |
| 991 | Nergal | [Nergal](https://megamitensei.fandom.com/wiki/Nergal) | Reaper (Tyrant em jogos antigos/DS2) | sim | Guerra/praga, recusou ajoelhar ao mensageiro de Ereshkigal, 14 guardas de Ea, casamento/controle do submundo; variante do perfil de DS2. |
| 992 | Tsukuyomi A | [Tsukuyomi](https://megamitensei.fandom.com/wiki/Tsukuyomi) | Amatsu (Genma no Dx2; Nahobino/boss em SMT V) | sim | Deus da lua, nascido do olho direito de Izanagi, segundo dos três filhos nobres, separação de Amaterasu. Sufixo "A" não é canon: duplicata/variante de nativo do SMT5. Também grafado Tsukiyomi. |
| 993 | Arianrhod | [Arianrhod](https://megamitensei.fandom.com/wiki/Arianrhod) | Megami | sim | Perfil é o do Dx2 (deusa galesa da lua, roda que leva os mortos, renascimento). |
| 994 | Alp | [Alp](https://megamitensei.fandom.com/wiki/Alp) | Night | sim | Perfil é o de Raidou Kuzunoha vs. The Soulless Army (demônio dos sonhos alemão, transforma-se em animais, bebe sangue/leite). |
| 995 | Abraxas | [Abraxas](https://megamitensei.fandom.com/wiki/Abraxas) | Fallen (Vile em NINE e Dx2) | sim | Ser supremo gnóstico depois anjo caído, cabeça de galo, corpo de serpente, chicote/escudo, "Abraxas Stones". |
| 996 | Gozuki | [Gozuki](https://megamitensei.fandom.com/wiki/Gozuki) | Touki (Brute nos jogos antigos) | sim | Perfil é o de Raidou 2/Devil Survivor (cabeça de boi, trabalha com Mezuki sob o Rei Enma, espanca/esfaqueia pecadores). |
| 997 | Mezuki | [Mezuki](https://megamitensei.fandom.com/wiki/Mezuki) | Touki (Brute nos antigos) | sim | Cabeça de cavalo, tortura e ressuscita os condenados para matar de novo. |
| 998 | Tengu | [Tengu](https://megamitensei.fandom.com/wiki/Tengu) | Yoma (Brute em Majin Tensei II) | sim | Perfil é o dicionário A-Mode DDS de SMT I (deus da montanha, rosto de homem/pássaro → sacerdote de rosto vermelho e nariz longo). |
| 999 | Susano-o A | [Susano-o](https://megamitensei.fandom.com/wiki/Susano-o) | Fury (Kishin nos antigos) | parcial | Perfil (texto do Dx2) diz "nascido de Izanagi e Izanami", mas na lore da wiki ele nasce de Izanagi ao lavar o rosto após Yomi — Izanami não é mãe nesse mito. Resto (banido de Takamagahara, Orochi, Kushinada, Kusanagi para Amaterasu) confere. Sufixo "A" não é canon: duplicata/variante de nativo do SMT5. |
| 1000 | Omoikane | [Omoikane](https://megamitensei.fandom.com/wiki/Omoikane) | Amatsu | sim | Perfil é o de SMT IV (deificação do pensamento, plano da dança de Ame no Uzume para tirar Amaterasu da caverna). |
| 1003 | Vetala | [Vetala](https://megamitensei.fandom.com/wiki/Vetala) | Haunt (Ghost/Spirit em alguns jogos) | sim | Perfil é o do Dx2 (tipo de Preta, o mais perigoso, cemitérios, reanima cadáveres). Nota: no Nocturne original EN foi chamado erroneamente de Rakshasa. |
| 1004 | Guedhe | [Guedhe](https://megamitensei.fandom.com/wiki/Guedhe) | Reaper | sim | Deus vodu da morte = Baron Samedi/Baron La Croix, cartola/fraque, Guinee, Encruzilhada Eterna, charutos/bebida; confere com os compêndios citados na wiki (Strange Journey/Soul Hackers) e o perfil oficial do Dx2. Typos no perfil: "to have ever live", "While also being" solto. |
| 1005 | Azrael | [Azrael](https://megamitensei.fandom.com/wiki/Azrael) | Herald | sim | Perfil é o do Dx2 (anjo da morte, livro de nomes, corpo coberto de olhos/bocas). |
| 1006 | Oshichi | [Oshichi](https://megamitensei.fandom.com/wiki/Oshichi) | Ghost/Haunt (Pyro Order nos Raidou) | sim | Filha de dono de quitanda da era Edo, queimada na fogueira, tentou incendiar de novo para rever o amante. |
| 1007 | Gdon | [Gdon](https://megamitensei.fandom.com/wiki/Gdon) | Beast (Holy no primeiro jogo) | sim | Perfil é o de Raidou (tigre-montaria de Durga, concedido para derrotar Mahisha). Também conhecido como Dawon. |
| 1008 | Hiroko | [Hiroko](https://megamitensei.fandom.com/wiki/Hiroko) | Heroína principal de SMT II (personagem, sem raça de demônio) | parcial | Perfil só diz "Main Character of Shin Megami Tensei II" — impreciso: ela é a heroína principal, não a protagonista (é o Aleph). |
| 1009 | Aleph | [Aleph](https://megamitensei.fandom.com/wiki/Aleph) | Protagonista de SMT II (personagem, sem raça de demônio) | sim | Perfil de uma linha ("Main Character of Shin Megami Tensei II") está correto — ele é de fato o protagonista; só é enxuto. |
| 1010 | Beth | [Beth](https://megamitensei.fandom.com/wiki/Beth) | Segunda heroína de SMT II (personagem jogável, sem raça de demônio) | parcial | Perfil idêntico ao de Hiroko/Aleph, impreciso: não é "a" personagem principal. |
| 1011 | Angel | [Angel](https://megamitensei.fandom.com/wiki/Angel) | Divine | sem perfil | `profile_en` é `null` no JSON. Já é demônio nativo do SMT5/Vengeance. |
| 1012 | Baphomet A | [Baphomet](https://megamitensei.fandom.com/wiki/Baphomet) | Vile (Fallen/Genma em jogos antigos) | sim | Perfil é o de Nocturne (ídolo dos Templários, cabeça de bode, depois ídolo das bruxas). Sufixo "A" não é canon: duplicata/variante de nativo do SMT5. |
| 1013 | Man Eater | [Man Eater](https://megamitensei.fandom.com/wiki/Man_Eater) | Haunt (Foul nos antigos; Undead no Dx2) | sim | Perfil é o do Dx2 (sedutora que devora homens, mesmo como zumbi). |
| 1014 | Ukobach | [Ukobach](https://megamitensei.fandom.com/wiki/Ukobach) | Fallen (Genma nos antigos; Pyro Order nos Raidou) | sim | Perfil é o de Raidou (mantém as caldeiras infernais a mando de Beelzebub, joga carvão em brasa; mantém até o "sic" de "Beelzebubs'"). |
| 1015 | Cu Sith | [Cu Sith](https://megamitensei.fandom.com/wiki/Cu_Sith) | Beast | sim | Fada escocesa em forma de cão, "cu" = cão, "sith" = fada, latido que alcança o horizonte. |
| 1016 | Chefei | [Chefei](https://megamitensei.fandom.com/wiki/Chefei) | Wilder (boss em Shin Megami Tensei: if..., mundo da Ganância; Dx2) | parcial | Núcleo confere: kitsune cuja força cresce com a ganância (baús abertos) e muda de forma, até a forma de nove caudas. Mas "magia de ilusão para extrair desejos" não consta na wiki, que a trata como provável criação original da Atlus (nome ligado a Jie Fei/Mo Xi). |
| 1017 | Hayagriva | [Hayagriva](https://megamitensei.fandom.com/wiki/Hayagriva) | Genma/Demigod (IMAGINE; Asura em Digital Devil Saga) | sim | Perfil é o de IMAGINE (Batou-Kannon, cabeça de cavalo, um dos seis aspectos de Avalokitesvara, aspecto irado que destrói o mal/ignorância, às vezes um dos Oito Vyaraja). |
| 1018 | Gandharva | [Gandharva](https://megamitensei.fandom.com/wiki/Gandharva) | Fairy (Holy em Megami Tensei II; Yoma em Giten/Persona) | sim | Perfil é o de IMAGINE (homem alado da cintura para cima e pássaro da cintura para baixo, amante das Apsaras, protetor do Soma, músico do céu, uma das Oito Legiões no budismo). |
| 1019 | Kinnari | [Kinnari](https://megamitensei.fandom.com/wiki/Kinnari) | Yoma (Megami em Majin Tensei) | sim | Perfil é o dicionário A-Mode DDS de SMT I (versão feminina do Kinnara, meio humana/meio cavalo; roubar as asas dela no banho permite casar com ela). "Kimnari" no perfil é a grafia do SMT I, não typo. |
| 1020 | Taowu | [Taown](https://megamitensei.fandom.com/wiki/Taown) | Wilder (Beast em Digital Devil Saga; Yoma em Devil Children) | sim | Um dos Si-xiong, cabeça humana e corpo de tigre, fronteira oeste da China, perturba a paz. Página da wiki é "Taown, also known as Taowu" (IMAGINE: Tao Wu); perfil próximo ao de SMT IV Apocalypse, com acréscimo não confirmado ("não ouve conselhos nem cai em armadilhas"). |
| 1021 | Aello | [Aello](https://megamitensei.fandom.com/wiki/Aello) | Flight (Fairy em Megami Tensei II; Wild Bird em IMAGINE, renome) | sim | Mais velha das três Harpias, filha de Thaumas e Electra, nome = "tempestade", bela e perfumada, montes Dikti em Creta, deusas da morte/arco-íris/vento. Quarta irmã Podarge é citada como "algumas fontes" — não confirmada no resumo da wiki. |
| 1022 | Celaeno | [Celaeno](https://megamitensei.fandom.com/wiki/Celaeno) | Flight (Fairy em Megami Tensei II; Wild Bird em IMAGINE, renome) | sim | Perfil é o de IMAGINE (nome = "escuridão/nuvem negra", esposa de Zéfiro com três filhos, bela/perfume, Dikti). Ressalva: a wiki é internamente inconsistente na ordem de idade — o "History" a chama de segunda mais velha, o compêndio de IMAGINE (e o perfil) de mais nova. Também grafada Kelaino. |
| 1023 | Ocypete | [Ocypete](https://megamitensei.fandom.com/wiki/Ocypete) | Flight (Fairy em Megami Tensei II; Wild Bird em IMAGINE, renome) | sim | Perfil é o de IMAGINE (serve a Hades capturando quem desafia a morte, irmãs de Íris, primas de Medusa/Górgonas, belas em Creta). Mesma ressalva de ordem de idade: perfil diz "a do meio", o "History" da wiki diz a mais nova. |
| 1024 | Albion | [Albion](https://megamitensei.fandom.com/wiki/Albion) | Entity | parcial | **Perfil contaminado**: começa com descrição de skill ("Chain Effect: Flair for the Dramatic…", dano ST do elemento explorado) e só depois traz a lore. A parte de lore confere (gigante primordial/régulo da Britânia, antes de Gogmagog, filho de Poseidon e Anfitrite). |
| 1025 | Yaksa | [Yaksa](https://megamitensei.fandom.com/wiki/Yaksa) | Brute (Touki em SMT I/Devil Survivor; Kishin em Megami Tensei) | sim | Perfil é o de SMT IV Apocalypse (espírito semideus servo do deus hindu da riqueza, guarda tesouros no Himalaia, "Yasha" no budismo, benevolente na Índia mas demônio devorador de homens no Japão). Grafia também canônica: Yaksha. |
| 1026 | Baek Yong | [Baek Yong](https://megamitensei.fandom.com/wiki/Baek_Yong) | Dragon (Wind Order em Raidou 2) | sim | Besta sagrada coreana que protege a nação, escamas brancas brilhantes, deificação do sol nascente no leste — mescla dos textos de Raidou 2 e do dicionário de SMT I. Variantes: Baek Young/Pek Yong. Typo no perfil: "said to be protect". |

## Resumo

- **Total: 49 entradas** (975–1026, com lacunas em 982, 1001 e 1002).
- **Perfil confere (sim): 41.**
- **Parcial: 6** — Law Hero (977), perfil de uma linha sem lore; Susano-o A (999), "nascido de Izanagi e Izanami"
  contraria o mito (nasce de Izanagi após Yomi); Hiroko (1008) e Beth (1010), perfil idêntico ao do Aleph e
  impreciso (heroínas, não protagonistas); Chefei (1016), "magia de ilusão" não consta na wiki; Albion (1024),
  perfil contaminado com descrição de skill ("Chain Effect: Flair for the Dramatic") antes da lore.
- **Sem perfil: 2** — Tadano Hitonari (985), `profile_en` é só "???"; Angel (1011), `profile_en` é `null`
  (e já é nativo do SMT5).
- **Trocado: 0.** Nenhum perfil é de outro demônio por inteiro. O caso mais próximo é Ophanim (983), mas o texto
  é o compêndio canônico de Persona Q (descrição de querubim aplicada ao Ophanim pela própria Atlus).
- **NÃO VERIFICADO: 0** quanto a existência/canon — todas as 49 entradas têm página na wiki. Personagens sem raça
  de demônio: Law Hero (977), Tadano Hitonari (985), Hiroko (1008), Aleph (1009), Beth (1010).
- **Duplicatas com sufixo "A" (não canon): 6** — Thor A (978), Shiva A (979), Moloch A (980), Tsukuyomi A (992),
  Susano-o A (999), Baphomet A (1012). Dessas, Thor, Shiva, Tsukuyomi, Susano-o e Baphomet já são nativos do SMT5.
- **Modelo trocado/emprestado:** nenhuma evidência nas páginas consultadas.
- **Grafias a notar:** Taotie (moderna) × Tao Tie (984); Taown/Taowu/Tao Wu (1020); Yaksa/Yaksha (1025);
  Baek Yong/Baek Young/Pek Yong (1026); Kelaino = Celaeno (1022); Kimnari é grafia do SMT I (1019);
  typos internos de perfil em 1004 e 1026; ordem de idade das Harpias diverge entre o "History" da wiki e os
  compêndios de IMAGINE seguidos pelos perfis (1021–1023).


# Auditoria SMT — Parte 5/6 (índices 1027–1075)

Fonte: Megami Tensei Wiki (megamitensei.fandom.com), via busca nas páginas de cada demônio/personagem.
Critérios: existência/canon e grafia; raça canônica principal (a mais recorrente/recente; variações relevantes anotadas);
`profile_en` × lore (sim / parcial / trocado / sem perfil canônico). Modelo trocado/emprestado só é afirmado com evidência —
nesta parte, nenhuma evidência nova de modelo trocado foi encontrada nas páginas consultadas, exceto o caso conhecido do
Holawaka (1046, dado pelo solicitante) e as duplicatas com sufixo "A" (ver observações).

| índice | nome | wiki (link) | raça canônica | perfil confere? | observações |
|---|---|---|---|---|---|
| 1027 | Macha | [Macha](https://megamitensei.fandom.com/wiki/Macha) | Flight (Genma só em Majin Tensei II; Wild Bird/Aerial são renomes) | parcial | Canon, grafia ok; parte do trio da Morrigan (guerra). O trecho final (marido Nuada, morte contra Balor) não consta no resumo da wiki e repete o desfecho atribuído a Nemhain (1030) — provável contaminação entre as irmãs do trio. |
| 1028 | Heimdall | [Heimdall](https://megamitensei.fandom.com/wiki/Heimdall) | Genma | sim | Bate com o compêndio de Soul Hackers citado na wiki (White God, Bifrost, Gjallarhorn, Loki no Ragnarok). Grafia antiga ocasional: Heimdal. |
| 1029 | David | [David (demon)](https://megamitensei.fandom.com/wiki/David_(demon)) | Fiend (Zoma só como ultimate boss em Devil Summoner) | sim | Violinista esqueleto da dança da morte; bate com compêndios de Strange Journey/SMT IV ("wandering minstrels" é variante de "gypsies/Romani"). |
| 1030 | Nemhain | [Nemhain](https://megamitensei.fandom.com/wiki/Nemhain) | Flight | sim | Trio da Morrigan; frenesi/pânico que faz aliados se atacarem, como na wiki. Grafia variante: Nemain. |
| 1031 | Ixtab | [Ixtab](https://megamitensei.fandom.com/wiki/Ixtab) | Reaper (Femme só em Devil Survivor 2) | sim | Deusa maia do suicídio (enforcamento), "Rope Woman"; perfil coerente. |
| 1032 | Jeanne d'Arc | [Jeanne d'Arc](https://megamitensei.fandom.com/wiki/Jeanne_d%27Arc) | Hero (Famed em SMT IV/Apocalypse; Fiend em NINE/IMAGINE) | sim | "Maid of Orléans", Guerra dos Cem Anos, fogueira, canonização — coerente. Erro de grafia no perfil: "Compienge" por Compiègne. |
| 1033 | Flynn | [Flynn](https://megamitensei.fandom.com/wiki/Flynn) | Human (protagonista; sem raça de demônio) | sim | Protagonista de SMT IV, como diz o perfil (uma linha). |
| 1034 | Nanashi | [Godslayer](https://megamitensei.fandom.com/wiki/Godslayer) / [SMT IV Apocalypse](https://megamitensei.fandom.com/wiki/Shin_Megami_Tensei_IV_Apocalypse) | Godslayer (protagonista; termo/raça de Apocalypse) | parcial | Protagonista de SMT IV Apocalypse: confirmado. Os parágrafos seguintes ("wishes of young men and women…", "person from sealed-off Tokyo in 203X") NÃO foram confirmados nas páginas consultadas — texto aparentemente inventado/adaptado pelo mod. |
| 1035 | Gabriel | [Gabriel](https://megamitensei.fandom.com/wiki/Gabriel) | Herald (Seraph em SMT I/III, renome) | sim | Um dos quatro arcanjos, mensageiro/Anunciação; já é demônio nativo do SMT5. |
| 1036 | Michael | [Michael](https://megamitensei.fandom.com/wiki/Michael) | Herald | sim | Líder dos quatro; nativo do SMT5. |
| 1037 | Uriel | [Uriel](https://megamitensei.fandom.com/wiki/Uriel) | Herald | sim | Um dos quatro; nativo do SMT5. |
| 1038 | Raphael | [Raphael](https://megamitensei.fandom.com/wiki/Raphael) | Herald | sim | Um dos quatro ("healer"); nativo do SMT5. Variante antiga: Raphaela. |
| 1039 | Vishnu Flynn | [Krishna](https://megamitensei.fandom.com/wiki/Krishna) | Deity (boss em Apocalypse; não invocável) | parcial | Canon como **Vishnu-Flynn** (com hífen): fusão forçada de Flynn com Krishna. Perfil essencialmente certo, mas simplifica ("merged with Lord Krishna", "Godslayer" entre aspas) e a grafia sem hífen diverge da wiki. |
| 1040 | Black Widow | [Black Widow](https://megamitensei.fandom.com/wiki/Black_Widow) | Wilder | sim | Perfil é praticamente o "History" da wiki (aranha venenosa + assassinas fictícias). |
| 1041 | Gu Huo Niao | [Gu Huo Niao](https://megamitensei.fandom.com/wiki/Gu_Huo_Niao) | Flight | sim | Ave chinesa que sequestra meninas; nome japonês Kokakucho. Typos no perfil ("tp"). |
| 1042 | Hannya | [Hannya](https://megamitensei.fandom.com/wiki/Hannya) | Brute (Yoma em MT II; Jaki em Majin Tensei II) | sim | Demônio feminino ciumento da máscara Noh; descrição coerente. Typo: "titled" por "tilted". |
| 1043 | Jahi | [Jahi](https://megamitensei.fandom.com/wiki/Jahi) | Femme (Night Order em Persona 1) | sim | Bate com o compêndio de Soul Hackers citado na wiki (consorte de Angra Mainyu/Ahriman, menstruação, cortesãs). Typo: "menustration". |
| 1044 | Seere | [Seere](https://megamitensei.fandom.com/wiki/Seere) | Fallen | sim | 70º espírito da Goetia, príncipe em cavalo alado; detalhes menores ("blonde", "ice-cold stare") não confirmados, sem contradição. |
| 1045 | Apsaras A | [Apsaras](https://megamitensei.fandom.com/wiki/Apsaras) | Yoma (Nymph em Strange Journey/SMT IV) | sim | Perfil é o lore do SMT5. Sufixo "A" não é canon: é duplicata/variante do mod de demônio já nativo do SMT5. |
| 1046 | Holawaka | [Holawaka](https://megamitensei.fandom.com/wiki/Holawaka) | Flight | sim | Caso conhecido: raça na tela do mod (Divindade) diverge da canônica Flight; modelo confere com a arte clássica (não confundir com Mahamayuri 63). Perfil bate com o compêndio de Devil Summoner citado na wiki (mensagem aos Galla, serpente, troca de pele); typos internos ("Holowaka", "simpy", "you body/skin"). |
| 1047 | Stolas | [Stolas](https://megamitensei.fandom.com/wiki/Stolas) | Fallen (Yoma/Therian nos jogos antigos) | sim | 36º espírito da Goetia, coruja coroada, 26 legiões, astronomia/ervas/pedras. |
| 1048 | Victor | [Victor](https://megamitensei.fandom.com/wiki/Victor) | Herald | parcial | Canon; a wiki registra Victor/Victoricus da visão de São Patrício, com a Atlus o definindo como anjo não-ortodoxo (há hipótese de ser São Victrício). "Guardian angel" e a função de "falar a vontade de Deus a futuros líderes" são interpretação do perfil, não fato fechado na wiki. |
| 1049 | Amon-Ra | [Amon-Ra](https://megamitensei.fandom.com/wiki/Amon-Ra) | Deity | sim | Fusão de Amun + Ra, deus supremo/solar do Egito. No SMT5 só é mencionado (antigo detentor do Trono), não aparece fisicamente. |
| 1050 | Haoma | [Haoma](https://megamitensei.fandom.com/wiki/Haoma) | Tree | sim | Planta sagrada/yazata zoroastriano, doador de vida; coerente com a wiki. |
| 1051 | Fionn mac Cumhaill A | [Fionn mac Cumhaill](https://megamitensei.fandom.com/wiki/Fionn_mac_Cumhaill) | Genma | sim | Perfil é o lore do SMT5 (Fianna, Deimne, Salmão do Conhecimento). Sufixo "A" não é canon: duplicata/variante de demônio já nativo do SMT5. |
| 1052 | Daphne | [Daphne](https://megamitensei.fandom.com/wiki/Daphne) | Tree | sim | Ninfa que vira loureiro fugindo de Apolo, via Peneu. |
| 1053 | Ahura Mazda | [Ahura Mazda](https://megamitensei.fandom.com/wiki/Ahura_Mazda) | Deity (Fury/Tenma em spin-offs) | sim | Perfil é o "History" da wiki (Ohrmazd, oposto Angra Mainyu/Ahriman). |
| 1054 | Ameretat | [Ameretat](https://megamitensei.fandom.com/wiki/Ameretat) | NÃO VERIFICADO como raça principal (Divine só em Devil Children; Judgement em Persona 2; sem aparição mainline como demônio) | sim | Perfil é o "History" da wiki (Amesha Spenta, longevidade, Haurvatat, oponente Shud). Grafias variantes: Amurtart/Amurtert. |
| 1055 | Apollo | [Apollo](https://megamitensei.fandom.com/wiki/Apollo) | Deity (só Kyuuyaku MT II como demônio; Sun em Persona 2) | sim | Perfil é o "History" da wiki (Olimpiano, filho de Zeus/Leto, gêmeo de Artemis, Python). Typo: "Hephaetsus". |
| 1056 | Minotaur | [Minotaur](https://megamitensei.fandom.com/wiki/Minotaur) | Variável: Beast (SMT IV, mais recente mainline), Jaki (MT II), Tyrant (MT I, boss), Touki (SMT Sega CD) | sim | Perfil é o "History" da wiki (Pasiphae, Touro de Creta, Poseidon/Minos). Sem raça única canônica. Não confundir com Asterius (palette swap/DLC em SMT IV). |
| 1057 | Tonatiuh | [Tonatiuh](https://megamitensei.fandom.com/wiki/Tonatiuh) | Fury (Omega em Devil Survivor 2) | sim | Deus solar/guerreiro asteca. |
| 1058 | Brigid | [Brigid](https://megamitensei.fandom.com/wiki/Brigid) | Megami | sim | Deusa irlandesa do lar, filha de Dagda, esposa de Bres. Grafia antiga: Brigit. |
| 1059 | Astaroth A | [Astaroth](https://megamitensei.fandom.com/wiki/Astaroth) | Tyrant (Vile em MT I) | sim | 29º espírito da Goetia, duque, 40 legiões, origem em Astarte. Sufixo "A" não é canon: duplicata/variante do mod. |
| 1060 | Raguel | [Raguel](https://megamitensei.fandom.com/wiki/Raguel) | Herald | sim | Arcanjo "Friend of God", justiça/vingança no Livro de Enoque. |
| 1061 | Remiel | [Remiel](https://megamitensei.fandom.com/wiki/Remiel) | Herald (Divine em Devil Survivor) | sim | Um dos sete arcanjos, visões/julgamento das almas. Grafia antiga nos jogos: Ramiel. |
| 1062 | Kushiel | [Kushiel](https://megamitensei.fandom.com/wiki/Kushiel) | Herald | sim | Um dos Sete Anjos da Punição; só SMT II (+ boss em Persona 2 PSP). Detalhes do perfil (chicote de fogo, terceiro céu) não contradizem a wiki. |
| 1063 | Kazfiel | [Kazfiel](https://megamitensei.fandom.com/wiki/Kazfiel) | Herald (Divine em SMT I/Majin Tensei/Devil Survivor) | sim | Kazbiel/Kazbeel, anjo do juramento que tentou arrancar de Michael o nome sagrado. |
| 1064 | Balor | [Balor](https://megamitensei.fandom.com/wiki/Balor) | Tyrant (Vile em Majin Tensei II) | sim | Rei caolho dos Fomorians, olho maligno mortal. Perfil grafa "Formorians". |
| 1065 | Bifrons | [Bifrons](https://megamitensei.fandom.com/wiki/Bifrons) | Fallen | sim | 46º espírito da Goetia; forma humana só sob ordem, velas em túmulos, almas dos mortos — bate com compêndio citado na wiki. |
| 1066 | Tlaloc | [Tlaloc](https://megamitensei.fandom.com/wiki/Tlaloc) | Genma | sim | Chuva/raio asteca, terceiro sol por 312 anos, Tlalocan. |
| 1067 | Raphael A | [Raphael](https://megamitensei.fandom.com/wiki/Raphael) | Herald | sim | Idêntico ao 1038. Sufixo "A" não é canon: duplicata/variante de nativo do SMT5. |
| 1068 | Nephthys | sem página própria — só menções em [Seth (demon)](https://megamitensei.fandom.com/wiki/Seth_(demon)) e [Osiris](https://megamitensei.fandom.com/wiki/Osiris) | NÃO VERIFICADO | sem perfil (canônico) | Nenhuma página de demônio Nephthys encontrada na wiki; ela só aparece como irmã/esposa de Set e irmã de Osiris/Isis nas páginas deles. O lore egípcio do perfil é genericamente correto, mas não há demônio canônico/raça para conferir — provável adição do mod. |
| 1069 | Leto | [Leto](https://megamitensei.fandom.com/wiki/Leto) | Deity (só Kyuuyaku MT II) | sim | Titanide filha de Coeus/Febe, mãe de Apolo/Artemis, perseguida por Hera, Delos, Tityus — coerente. |
| 1070 | Mormo | sem página própria — só menções em [Volvo](https://megamitensei.fandom.com/wiki/Volvo) e [Empusa](https://megamitensei.fandom.com/wiki/Empusa) | NÃO VERIFICADO | sem perfil (canônico) | Nenhuma página de demônio Mormo encontrada; a wiki só a cita como boogeyman grego (Mormolyce) ao lado de Bombo/Empusa/Hecate. Perfil bate com o folclore grego genérico, mas sem demônio canônico/raça — provável adição do mod. |
| 1071 | Tlazolteotl | [Tlazolteotl](https://megamitensei.fandom.com/wiki/Tlazolteotl) | Megami (Night Order em Persona 1) | sim | Deusa asteca da imundície/purificação, Tlaelquani. |
| 1072 | Macha A | [Macha](https://megamitensei.fandom.com/wiki/Macha) | Flight | parcial | Idêntico ao 1027, inclusive a contaminação Nuada/Balor. Sufixo "A" não é canon: duplicata/variante do mod. |
| 1073 | Dark Elf | [Dark Elf](https://megamitensei.fandom.com/wiki/Dark_Elf) | Fairy | sim | Dökkálfar × Ljósálfar; perfil genérico de fantasia/mitologia nórdica, sem contradição com a wiki. |
| 1074 | Volvo | [Volvo](https://megamitensei.fandom.com/wiki/Volvo) | Femme | sim | Canon com essa grafia mesmo: a wiki confirma que "Volvo" é corruptela de Bombo (Hipólito), demonização de Hecate. |
| 1075 | Pachacamac | [Pachacamac](https://megamitensei.fandom.com/wiki/Pachacamac) | Vile | sim | Perfil é o compêndio de Strange Journey/Apocalypse citado na wiki (espírito da terra, criador, deus do mar/terremotos). Grafia antiga em Devil Summoner: Pachachamac. |

## Resumo

- **Total: 49 entradas** (1027–1075).
- **Perfil confere (sim): 42.**
- **Parcial: 5** — Macha (1027) e Macha A (1072), contaminação com Nemhain no desfecho Nuada/Balor;
  Nanashi (1034), parágrafos finais não confirmados; Vishnu Flynn (1039), grafia canônica é Vishnu-Flynn e perfil simplificado;
  Victor (1048), "guardian angel" é interpretação, não fato fechado.
- **Sem perfil canônico: 2** — Nephthys (1068) e Mormo (1070): sem página de demônio na wiki, raça NÃO VERIFICADA;
  lore genérico correto, prováveis adições do mod.
- **Trocado: 0.** Nenhum perfil é de outro demônio por inteiro.
- **Raça NÃO VERIFICADA / sem raça única: 4** — Ameretat (1054, só spin-offs), Minotaur (1056, varia por jogo),
  Nephthys (1068), Mormo (1070).
- **Duplicatas com sufixo "A" (não canon): 5** — Apsaras A (1045), Fionn mac Cumhaill A (1051), Astaroth A (1059),
  Raphael A (1067), Macha A (1072). Raphael A e Macha A repetem o perfil de outra entrada desta mesma parte (1038 e 1027);
  Apsaras, Fionn e Raphael já são nativos do SMT5.
- **Modelo trocado/emprestado:** nenhuma evidência nova nas páginas consultadas. Caso conhecido mantido:
  Holawaka (1046) — raça na tela Divindade × canônica Flight, modelo confere com a arte clássica, distinto de Mahamayuri (63).
- **Grafias a notar:** Vishnu-Flynn (hífen), Ramiel→Remiel, Brigit→Brigid, Raphaela→Raphael, Heimdal→Heimdall,
  Nemain→Nemhain, Pachachamac→Pachacamac; typos internos de perfil em 1032, 1041, 1042, 1043, 1046, 1055, 1064.


# Auditoria SMT — parte 6/6 (mod Demon and Skill Expansion, SMT5V)

Fonte de verificação: Megami Tensei Wiki (megamitensei.fandom.com), via busca/leitura de páginas. 45 entradas: índices 1076–1100, 1119–1134 e 1197–1200.

Critérios: "raça canônica" = raça principal/mais recorrente (ou a de SMT V quando aplicável); variantes relevantes vão nas observações. "Perfil confere?" = sim / parcial / trocado / sem perfil / NÃO VERIFICADO. Modelo trocado/emprestado só é afirmado com evidência explícita.

| índice | nome | wiki (link) | raça canônica | perfil confere? | observações |
|---:|---|---|---|---|---|
| 1076 | Kukunochi | [Kukunochi](https://megamitensei.fandom.com/wiki/Kukunochi) | Tree | sim | Deus das árvores, tb. Kugunochi, guardião de casas com Toyouke-Hime; bate com o compêndio de Soul Hackers citado na wiki. |
| 1077 | Drag Queen | [Drag Queen](https://megamitensei.fandom.com/wiki/Drag_Queen) | Undead | sim | Homens cross-dressers mortos com suas roupas que viraram zumbis; compêndio de Soul Hackers. |
| 1078 | Sedna | [Sedna](https://megamitensei.fandom.com/wiki/Sedna) | Lady | sim | Deusa inuíte do mar; núcleo confere. Detalhes (um olho, casa de pedra/ossos de baleia, só xamãs veem) não confirmados integralmente no trecho da wiki. |
| 1079 | Janus | [Janus](https://megamitensei.fandom.com/wiki/Janus) | Yoma | sim | Deus romano de portas/escolhas/começos e fins, duas faces; boss em SMT II, Guardian em if..., Star Arcana em Persona. |
| 1080 | Yuki Jyorou | [Yuki Jyorou](https://megamitensei.fandom.com/wiki/Yuki_Jyorou) | Femme | sim | Grafia exata da wiki; subtipo de Yuki-onna, episódio do bebê que pesa. Typo no perfil do mod: "apppears". |
| 1081 | Mercurius | [Mercurius](https://megamitensei.fandom.com/wiki/Mercurius) | Yoma | sim | Comércio/velocidade/mensageiro dos Dii Consentes e parte alquímica (equiparado à Pedra Filosofal) confirmados na wiki; texto próximo ao compêndio de Persona 5. |
| 1082 | Sariel | [Sariel](https://megamitensei.fandom.com/wiki/Sariel) | Herald | sim | Um dos sete arcanjos, anjo da morte, vigia almas, governa fases da lua, caiu por revelar o segredo, evil eye — tudo confirmado. Variantes: Divine/Hallel em outros jogos; Undead como boss em NINE. |
| 1083 | Akemi Nakajima | [Akemi Nakajima](https://megamitensei.fandom.com/wiki/Akemi_Nakajima) | — (personagem humano) | parcial | Protagonista de Digital Devil Story/Megami Tensei, gênio de computação, criou o Demon Summoning Program, reencarnação de Izanagi, ligado a Loki, Yumiko Shirasagi e Lucifer: núcleo correto. Mas o texto é enfeitado pelo mod; "campus massacre", "progenitor of all Devil Summoners" e formulações filosóficas NÃO VERIFICADOS como cânone literal. |
| 1084 | Loki A | [Loki](https://megamitensei.fandom.com/wiki/Loki) | Tyrant | sim | Deus nórdico caprichoso/astuto, irmão de sangue de Odin, punido, ligado à morte de Baldur. Sufixo "A" não é grafia canônica: variante/rótulo do mod. Deity em SMT I. |
| 1085 | Fudou Myouou | [Fudou Myouou](https://megamitensei.fandom.com/wiki/Fudou_Myouou) | Deity | sim | Nome japonês de Acala; chefe dos Cinco Reis da Sabedoria, espada/lasso/chamas, servos Kongara e Seitaka. Kishin em Majin Tensei II. |
| 1086 | Kundali Vidyaraja | [Kundali Vidyaraja](https://megamitensei.fandom.com/wiki/Kundali_Vidyaraja) | Kishin | sim | Tb. Gundari/Gundari Myouou; um dos cinco Wisdom Kings, dispensa o Amrita, manifestação de Ratnasambhava — confirmado. Magatama "Gundari" em Nocturne; Justice Arcana em Persona 2. |
| 1087 | Ksitigarbha | [Ksitigarbha](https://megamitensei.fandom.com/wiki/Ksitigarbha) | — (personagem menor, sem raça confirmada) | sim | Bodhisattva do budismo do Leste Asiático, voto pelos seis mundos e de esvaziar os infernos; praticamente o histórico da wiki. Nome sem diacrítico (wiki usa Kṣitigarbha no texto, como o perfil); typo "boddhisattva" no mod. Aparição menor em Majin Tensei. |
| 1088 | The Frost Five | [Frost Five](https://megamitensei.fandom.com/wiki/Frost_Five) | Ranger | sim | Strawberry, Blue Hawaii, Lemon, Melon e Milk Frosts formam grupo de super-heróis; Dr. Thrill desistiu deles — compêndio de Soul Hackers. Nome principal na wiki: Frost Five ("The Frost Five" em Liberation Dx2). Raça varia: Ranger (Soul Hackers), Hero (Devil Survivor 2 Record Breaker), Warrior (Dx2). |
| 1089 | Sheeva | — sem página (NÃO VERIFICADO) | NÃO VERIFICADO | NÃO VERIFICADO | Busca direcionada site:megamitensei.fandom.com Sheeva retornou zero resultados; nenhuma evidência de cânone Megami Tensei. Perfil é lenda inventada do mod (Parvati cria um Frost à imagem de Shiva, "Frost of Destruction", dois braços). O próprio perfil o descreve como Jack Frost, mas não há evidência documental de modelo emprestado. Provável criação original do mod. |
| 1090 | Nian | [Nian Shou](https://megamitensei.fandom.com/wiki/Nian_Shou) | — (Persona, sem raça clássica) | sim | Besta chinesa do Ano Novo, ataques a aldeias/crianças, aparência de leão/cão; bate com o histórico da wiki. Nome canônico principal: Nian Shou (Nian é forma alternativa). Persona em Persona 5: The Phantom X. |
| 1091 | Daji | [Daji](https://megamitensei.fandom.com/wiki/Daji) | Yoma | sim | Concubina favorita do rei Zhou, queda dos Shang, antagonista em Fengshen Yanyi, possuída por espírito de raposa de nove caudas. Ressalva: comparação com "Chefei" NÃO VERIFICADA. Raça Yoma em Devil Children. |
| 1092 | Asahi | [Asahi](https://megamitensei.fandom.com/wiki/Asahi) | ?? (Dx2) / humana parceira | parcial | ERRO central: não é a "Main Character" de SMT IV Apocalypse — o protagonista é Nanashi; Asahi é parceira/personagem principal e protagonista só do prequel Asahi Side. O restante (desejos dos jovens, coragem contra futuro determinado, "embodiment of a person from sealed-off Tokyo in 203X") é lore exata dela no Liberation Dx2. |
| 1093 | Astarte | [Astarte](https://megamitensei.fandom.com/wiki/Astarte) | Tyrant | sim | Perfil é o compêndio exato de Persona 5 (deusa da fertilidade, "Queen of Heaven" na Bíblia; inclusive o typo "fertilty" consta na wiki). Empress Arcana em Persona. Modelo: segundo a megatenwiki (fora da fandom), o design de Astarte em Giten é essencialmente versão feminina do Astaroth de SMT — evidência não confirmada na fandom. |
| 1094 | Ariadne | [Ariadne](https://megamitensei.fandom.com/wiki/Ariadne) | — (Fortune Arcana) | sim | Persona, não demônio clássico; filha de Minos, ajudou Teseu contra o Minotauro com novelo de lã; compêndio de Persona 5. |
| 1095 | Asterius | [Asterius](https://megamitensei.fandom.com/wiki/Asterius) | Beast | sim | Perfil = compêndio de SMT IV. Modelo emprestado COM evidência: a wiki diz que Asterius é palette swap do Minotaur. |
| 1096 | Demiurge | [Demiurge](https://megamitensei.fandom.com/wiki/Demiurge) | Vile | sim | Tb. Yaldabaoth; deus imperfeito gnóstico, criador do mundo material, proclama-se Deus, expulsa Adão/Eva, prende almas — compêndio de Strange Journey. Tyrant em Devil Summoner/Card Summoner antigos. |
| 1097 | Paimon | [Paimon](https://megamitensei.fandom.com/wiki/Paimon) | Fallen | sim | Um dos 72 da Goetia, rei, rosto de mulher, coroa de joias, camelo de uma corcova, ensina ciências/artes/segredos. Última frase (beneficiados param de se esforçar) é interpretação não confirmada literalmente. |
| 1098 | Nemissa | [Nemissa](https://megamitensei.fandom.com/wiki/Nemissa) | Cyber | sim | Perfil = compêndio de Soul Hackers 2, incl. lenda algonquina da donzela das estrelas e Cloud-carrier. Cyber em Soul Hackers 2; no Soul Hackers original é heroína jogável classificada Human por possuir Hitomi. Typo no mod: "maned" por "named". |
| 1099 | Tezcatlipoca A | [Tezcatlipoca](https://megamitensei.fandom.com/wiki/Tezcatlipoca) | Vile | sim | Deus criador asteca, "smoking mirror", guerra, primeiro sol derrubado por Quetzalcoatl; compatível com compêndio de SMT IV Apocalypse. Sufixo "A" = variante do mod. Zealot em Strange Journey/SMT IV/Apocalypse. |
| 1100 | Ideo Hazama | [Ideo Hazama](https://megamitensei.fandom.com/wiki/Ideo_Hazama) | Majinnou (Deity Emperor) | parcial | Antagonista de SMT if...: estudante alvo de bullying, usa o Demon Summoning Program, transporta a escola para o Expanse, masmorras dos pecados capitais — núcleo correto. Texto enfeitado: "monarch of the underworld" (canônico: governante do Expanse/Deity Emperor), "single night of vengeance" e "binding the abyss" NÃO VERIFICADOS literalmente. |
| 1119 | Ares | [Ares](https://megamitensei.fandom.com/wiki/Ares) | Fury | sim | Deus grego da guerra, violento/cruel, odiado pelos outros deuses, oposição a Atena; compêndio de SMT IV Apocalypse. |
| 1120 | Sobek | [Sobek](https://megamitensei.fandom.com/wiki/Sobek) | Avatar | sem perfil | profile_en null. Deus egípcio cabeça de crocodilo, Nilo, guerra/fertilidade. Avatar em if...; Holy em Megami Tensei antigo; grafia "Sebek" aparece em lista de Avatar de if.... |
| 1121 | Sarasvati A | [Sarasvati](https://megamitensei.fandom.com/wiki/Sarasvati) | Megami | sim | Lore correta (consorte de Brahma, rio/"one who flows", música/arte), mas o perfil mistura "Chain Effect: Echoes of Purity", mecânica aparentemente do mod, não lore canônica. Sufixo "A" = variante do mod. Nymph em Strange Journey/SMT IV; Megami inclusive em SMT V/Vengeance. |
| 1122 | Kikuri Hime A | [Kikuri-Hime](https://megamitensei.fandom.com/wiki/Kikuri-Hime) | Lady | sim | Deusa de Shirayama/Shirayama-Hime, mediou Izanagi/Izanami em Yomi, amor/casamento, etimologia "kukuri" — compêndios conferem. Grafia canônica com hífen (Kikuri-Hime); sufixo "A" = variante do mod. Tb. Megami/Nymph/Genma em jogos específicos; Lady em SMT V. |
| 1123 | Vesta | [Vesta](https://megamitensei.fandom.com/wiki/Vesta) | Lady | sim | Deusa romana virgem da lareira/castidade/casa/família; Vestal Virgins com voto de castidade; praticamente o histórico da wiki. Typo no mod: "home family" sem vírgula/"and". |
| 1124 | Maitreya | [Maitreya](https://megamitensei.fandom.com/wiki/Maitreya) | Deity | sim | Perfil exato do compêndio de SMT IV Apocalypse (sucessor do Buda, "loving-kindness", Tusita Heaven, Buda em 5.670.000.000 anos). Fury na forma Mitra-Buddha. |
| 1125 | Sekhmet | [Sekhmet](https://megamitensei.fandom.com/wiki/Sekhmet) | Lady | sim | Deusa leoa da medicina/pragas, aspecto guerreiro de Hathor, serva de Ra, massacre da humanidade, cerveja tingida de vermelho, embriaguez e retorno a Hathor — núcleo confirmado na wiki. |
| 1126 | Dullahan | [Dullahan (demon)](https://megamitensei.fandom.com/wiki/Dullahan_(demon)) | Ghost | sim | Perfil exato do compêndio de SMT IV (faerie irlandesa, presságio de morte, Coiste Bodhar, carrega a cabeça, feminino na lenda original). Ghost em SMT IV; Haunt nos Megami Tensei antigos, Fairy/Specter/Femme/Genma em outros. |
| 1127 | Ashtar | [Ashtar](https://megamitensei.fandom.com/wiki/Ashtar) | Deity | sim | Attarm/Athtar/Astar, deus astral semítico, contrapartida masculina de Astarte, deus guerreiro, rival de Baal no Ciclo de Baal — confirmado. Detalhes Shapash/Asherah-rei não vistos no trecho da wiki, sem contradição. Único jogo: SMT II (Deity). |
| 1128 | Mammon | [Mammon](https://megamitensei.fandom.com/wiki/Mammon) | Vile | sim | Demônio de alto escalão, um dos sete príncipes do Inferno, Ganância — confirmado. Embaixador do Inferno na Inglaterra (Dictionnaire Infernal) e "Gospel of Mammonism" (Carlyle) não vistos no trecho da wiki, sem contradição. Vile em MT II/Kyuuyaku/if...; Akuma em Devil Children. |
| 1129 | Melusine | [Melusine](https://megamitensei.fandom.com/wiki/Melusine) | Beast | sim | Perfil idêntico ao histórico da wiki (espírito feminino de água doce, fontes/rios sagrados, serpente/peixe da cintura para baixo, às vezes asas/duas caudas). Beast em if...; Snake em Giten. |
| 1130 | Trish | [Trish](https://megamitensei.fandom.com/wiki/Trish) | Fairy | sim | NPC de Persona; perfil exato da wiki (serviço de recuperação caro em masmorras, exilada por Oberon por ganância, só volta após boas ações). |
| 1131 | Inaruna | [Inaruna](https://megamitensei.fandom.com/wiki/Inaruna) | Koki | sim | Boss final de Devil Summoner; princesa do reino fundado pelo clã Hata, executada, espírito vingativo selado — confirmado. Segunda metade (rainhas sacerdotisas, poder excepcional) não vista no trecho da wiki, sem contradição. Koki em Devil Summoner; Lady no Dx2. Typo no mod: "prossessed". |
| 1132 | Shiwanna | [Shiwanna](https://megamitensei.fandom.com/wiki/Shiwanna) | Yoma | sim | Perfil exato do compêndio de SMT IV Apocalypse (folclore Pueblo, "cloud people", mortos viram cloud people, montanhas abaixo de lagos/oceanos). |
| 1133 | Ukano Mitama | [Ukano Mitama](https://megamitensei.fandom.com/wiki/Ukano_Mitama) | Avatar | sim | Lore = compêndio de SMT IV Apocalypse (espírito do arroz, cinco grãos, Kojiki/Nihon Shoki, santuários Inari), mas mistura "Chain Effect: Miketsu's Protection", mecânica aparentemente do mod. Typo "Tradtionally" consta tb. na wiki. Dx2 grafa Ukanomitama. |
| 1134 | Kaiming Shou | [Kaiming Shou](https://megamitensei.fandom.com/wiki/Kaiming_Shou) | Avatar | sem perfil | profile_en null. Besta chinesa guardiã dos nove portões do Monte Kunlun, corpo de tigre e nove cabeças humanas; Avatar em Strange Journey/IV/Apocalypse/Soul Hackers. |
| 1197 | Pixie A | [Pixie](https://megamitensei.fandom.com/wiki/Pixie) | Fairy | sem perfil | profile_en null. Pixie canônica é Fairy (inclusive SMT V/Vengeance); sufixo "A" = variante do mod. |
| 1198 | Shiva | [Shiva](https://megamitensei.fandom.com/wiki/Shiva) | Fury | sim | Perfil exato do compêndio de SMT V (destruição/criação, mais adorado junto com Vishnu, purifica destruindo e reconstrói, quatro mãos/um rosto/três olhos, trishula, raio do terceiro olho). Fury na maioria dos jogos, incl. SMT V/Vengeance. |
| 1199 | Angel | [Angel](https://megamitensei.fandom.com/wiki/Angel) | Divine | sim | Perfil exato do compêndio de SMT V (nona das nove ordens, mais próximos dos humanos, vigiam e avisam). DUPLICADO com o índice 1200 (mesmo nome e perfil). |
| 1200 | Angel | [Angel](https://megamitensei.fandom.com/wiki/Angel) | Divine | sim | Idêntico ao índice 1199: entrada duplicada no mod. |

## Resumo e contagens

- Total: 45 entradas.
- Perfil confere: sim 38 · parcial 3 (1083 Akemi Nakajima, 1092 Asahi, 1100 Ideo Hazama) · trocado 0 · sem perfil 3 (1120 Sobek, 1134 Kaiming Shou, 1197 Pixie A) · NÃO VERIFICADO 1 (1089 Sheeva).
- Cânone confirmado com página na fandom: 44/45. Sem página/sem evidência de cânone: 1 (1089 Sheeva).
- Variantes com sufixo "A" (entidade base canônica, nome não canônico): 5 — 1084 Loki A, 1099 Tezcatlipoca A, 1121 Sarasvati A, 1122 Kikuri Hime A, 1197 Pixie A.
- Personagens/Personas sem raça demoníaca clássica: 1083 Akemi Nakajima (humano), 1087 Ksitigarbha (menor, sem raça), 1090 Nian (Persona P5X; nome principal Nian Shou), 1092 Asahi (humana parceira; ?? no Dx2), 1094 Ariadne (Fortune Arcana). Trish (1130) é NPC mas a wiki confirma raça fairy.
- Modelo emprestado com evidência: 1095 Asterius = palette swap do Minotaur (wiki). 1093 Astarte (Giten) = design versão feminina do Astaroth segundo a megatenwiki, NÃO confirmado na fandom. Nenhum outro caso afirmado.
- Chain Effect (mecânica do mod) misturado ao perfil de lore: 1121 Sarasvati A e 1133 Ukano Mitama.
- Duplicidade: Angel em 1199 e 1200, perfil idêntico.
- Typos no profile_en do mod: "apppears" (1080), "boddhisattva" (1087), "fertilty" (1093, consta tb. na wiki), "maned" (1098), "home family" (1123), "prossessed" (1131), "Tradtionally" (1133, consta tb. na wiki).

## Problemáticos

1. 1089 Sheeva — sem cânone verificável: busca site:megamitensei.fandom.com retornou zero resultados; raça e perfil NÃO VERIFICADOS. Perfil é lenda inventada sobre um Jack Frost imitador de Shiva; tratar como criação original do mod, não traduzir como lore oficial.
2. 1092 Asahi — erro factual: "Main Character of Shin Megami Tensei IV Apocalypse" está errado (protagonista é Nanashi). Restante é lore exata do Dx2.
3. 1083 Akemi Nakajima e 1100 Ideo Hazama — personagens reais, mas perfis são textos épicos enfeitados do mod, não compêndio canônico; exageros marcados NÃO VERIFICADOS na tabela.
4. Sufixos "A" (1084, 1099, 1121, 1122, 1197) — não são grafia canônica; decidir na tradução se mantém o rótulo do mod.
5. Chain Effects dentro do perfil (1121, 1133) — separar mecânica de lore ao traduzir.
6. Sem perfil: 1120 Sobek, 1134 Kaiming Shou, 1197 Pixie A (profile_en null nos três).
7. Angel duplicado: 1199 = 1200.
8. Grafias divergentes do cânone: Nian (principal: Nian Shou), Kikuri Hime (Kikuri-Hime), The Frost Five (principal: Frost Five), Ksitigarbha sem diacrítico.
