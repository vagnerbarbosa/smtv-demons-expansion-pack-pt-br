# NKMBaseTable — Holawaka 1046 campo a campo (2026-12-27)

Secoes TBCR: [(464, 1201), (368, 1201), (1, 50), (40, 159), (12, 1)] (0=base 1201x464, 1=inimigo 1201x368, 2=racas 0-49, 3=curva de nivel, 4=caps 200)

Populacoes: usable=546 mod-usable=109 enc_mod=22 [1000, 1003, 1004, 1006, 1007, 1012, 1014, 1015, 1017, 1018, 1019, 1020, 1021, 1022, 1023, 1025, 1041, 1042, 1046, 1047, 1052, 1071] party-usable=338 template-dummy=85

## Foco

| ID | nome | raca | Nv | HP/MP base | HP/MP inimigo | byte24 | campo1 | innate | learn | trait | drop |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 58 | Jack Frost | 17 Fairy | 25 | 119/153 | 200/150 | 1 | 58 | [(220, 'Jack Bufula'), (29, 'Ice Breath'), (1097, 'Tag')] | [(26, 'Ice Block'), (27, 'Mahama'), (28, 'Resist Light')] | 634 Fickle Personality | 350 Jack Frost's Essence |
| 63 | Mahamayuri | 10 Deity | 60 | 320/360 | 640/360 | 1 | 63 | [(34, 'Blossoming Cyclone'), (59, 'Wind Breath'), (475, 'Abyssal Mask')] | [(61, 'Force Pleroma'), (62, 'Endure'), (64, 'Diamrita')] | 445 Radiant Mantra | 2 Chakra Drop |
| 69 | Mokoi | 31 Night | 16 | 88/90 | 157/90 | 1 | 69 | [(89, 'Pulinpa'), (95, 'Dustoma')] | [(17, 'Zio'), (18, 'Trafuri')] | 588 Compounded Calamity | 357 Mokoi's Essence |
| 1041 | Gu Huo Niao | 28 Femme | 42 | 197/200 | 400/200 | 1 | 1041 | [(182, 'Hysterical Slap'), (14, 'Fire Breath'), (90, 'Tentarafoo')] | [(43, 'Purple Smoke'), (44, 'Fire Debuff'), (45, 'True Agidyne')] | 756 Wretched Blow | 38 Sleep Gem |
| 1042 | Hannya | 21 Jaki | 24 | 110/135 | 215/135 | 1 | 1042 | [(210, 'Madness Needle'), (14, 'Fire Breath'), (91, 'Marin Karin')] | [(25, 'Needle Spray'), (26, 'Curse Siphon'), (27, 'Pierce Armor')] | 588 Compounded Calamity | 37 Poison Gem |
| 1046 | Holawaka | 13 Holy | 11 | 75/77 | 120/77 | 1 | 1046 | [(1, 'Agi'), (195, 'Bouncing Claw')] | [(12, 'Dia'), (13, 'Light Mana Aid'), (14, 'Hama')] | 634 Fickle Personality | 2 Chakra Drop |
| 1047 | Stolas | 30 Fallen | 9 | 70/65 | 117/65 | 1 | 1047 | [(61, 'Mudo')] | [(10, 'Life Drain'), (11, 'Pulinpa'), (12, 'Rakunda')] | 605 Dark Enhancer | 22 Dark Shard |
| 1052 | Daphne | 19 Jirae | 16 | 80/98 | 143/98 | 1 | 1052 | [(103, 'Dia'), (54, 'Mazan'), (134, 'Rakunda')] | [(17, 'Makajama'), (18, 'Media'), (19, 'Taunt')] | 589 Burden of Talent | 20 Force Shard |

## Secao 0 — i32 alinhado, 1046 vs usable (n=545)

| off | 1046 | freq | distintos | min–max | leitura |
|---|---|---|---|---|---|
| 0 | 1046 | 0/545 | 545 | 1–1134 | continuo/ID |
| 4 | 1046 | 0/545 | 545 | 1–1134 | continuo/ID |
| 8 | 65549 | 11/545 | 88 | 28–16842787 | continuo/ID |
| 12 | 33619968 | 202/545 | 13 | 16842752–83951616 | categorico |
| 16 | 1 | 204/545 | 4 | 1–5 | categorico |
| 20 | 11 | 4/545 | 98 | 1–99 | continuo/ID |
| 24 | 16842753 | 541/545 | 4 | 16842753–50462977 | categorico |
| 28 | 83911168 | 540/545 | 5 | 83911168–83911175 | categorico |
| 32 | 100 | 545/545 | 1 | 100–100 | categorico |
| 36 | 70 | 545/545 | 1 | 70–70 | categorico |
| 40 | 100 | 545/545 | 1 | 100–100 | categorico |
| 44 | 0 | 540/545 | 6 | 0–945 | categorico |
| 48 | 75 | 2/545 | 317 | 32–999 | continuo/ID |
| 52 | 77 | 1/545 | 288 | 40–999 | continuo/ID |
| 56 | 20 | 65/545 | 12 | 17–28 | categorico |
| 60 | 23 | 65/545 | 15 | 13–27 | categorico |
| 64 | 8 | 6/545 | 91 | 2–107 | continuo/ID |
| 68 | 12 | 8/545 | 86 | 4–113 | continuo/ID |
| 72 | 12 | 10/545 | 97 | 4–133 | continuo/ID |
| 76 | 11 | 10/545 | 78 | 3–110 | continuo/ID |
| 80 | 8 | 5/545 | 81 | 4–110 | continuo/ID |
| 84 | 18 | 18/545 | 24 | 3–33 | continuo/ID |
| 88 | 21 | 45/545 | 20 | 11–33 | categorico |
| 92 | 22 | 47/545 | 25 | 8–38 | continuo/ID |
| 96 | 20 | 96/545 | 20 | 10–36 | categorico |
| 100 | 18 | 63/545 | 18 | 12–29 | categorico |
| 104 | 2826 | 36/545 | 29 | 266–16845578 | continuo/ID |
| 108 | 10 | 39/545 | 88 | 1–22598 | continuo/ID |
| 112 | 0 | 544/545 | 2 | 0–327680 | categorico |
| 116 | 0 | 472/545 | 73 | 0–7925 | continuo/ID |
| 120 | 100 | 539/545 | 3 | 0–1000 | categorico |
| 124 | 4 | 545/545 | 1 | 4–4 | categorico |
| 128 | 0 | 545/545 | 1 | 0–0 | categorico |
| 132 | 1 | 3/545 | 353 | 1–1231 | continuo/ID |
| 136 | 195 | 0/545 | 216 | 0–1180 | continuo/ID |
| 140 | 0 | 90/545 | 200 | 0–1171 | continuo/ID |
| 144 | 0 | 337/545 | 111 | 0–1178 | continuo/ID |
| 148 | 0 | 529/545 | 15 | 0–1097 | categorico |
| 152 | 0 | 539/545 | 7 | 0–1077 | categorico |
| 156 | 0 | 543/545 | 3 | 0–753 | categorico |
| 160 | 0 | 544/545 | 2 | 0–475 | categorico |
| 164 | 0 | 545/545 | 1 | 0–0 | categorico |
| 168 | 0 | 545/545 | 1 | 0–0 | categorico |
| 172 | 0 | 545/545 | 1 | 0–0 | categorico |
| 176 | 0 | 545/545 | 1 | 0–0 | categorico |
| 180 | 12 | 4/545 | 98 | 0–99 | continuo/ID |
| 184 | 97 | 1/545 | 222 | 0–1081 | continuo/ID |
| 188 | 13 | 2/545 | 97 | 0–98 | continuo/ID |
| 192 | 431 | 2/545 | 234 | 0–1079 | continuo/ID |
| 196 | 14 | 0/545 | 86 | 0–99 | continuo/ID |
| 200 | 67 | 0/545 | 215 | 0–1077 | continuo/ID |
| 204 | 0 | 520/545 | 15 | 0–99 | categorico |
| 208 | 0 | 521/545 | 12 | 0–1178 | categorico |
| 212 | 0 | 545/545 | 1 | 0–0 | categorico |
| 216 | 0 | 545/545 | 1 | 0–0 | categorico |
| 220 | 0 | 545/545 | 1 | 0–0 | categorico |
| 224 | 0 | 545/545 | 1 | 0–0 | categorico |
| 228 | 0 | 545/545 | 1 | 0–0 | categorico |
| 232 | 0 | 545/545 | 1 | 0–0 | categorico |
| 236 | 0 | 545/545 | 1 | 0–0 | categorico |
| 240 | 0 | 545/545 | 1 | 0–0 | categorico |
| 244 | 0 | 545/545 | 1 | 0–0 | categorico |
| 248 | 0 | 545/545 | 1 | 0–0 | categorico |
| 252 | 0 | 545/545 | 1 | 0–0 | categorico |
| 256 | 0 | 545/545 | 1 | 0–0 | categorico |
| 260 | 0 | 545/545 | 1 | 0–0 | categorico |
| 264 | 0 | 545/545 | 1 | 0–0 | categorico |
| 268 | 0 | 545/545 | 1 | 0–0 | categorico |
| 272 | 0 | 545/545 | 1 | 0–0 | categorico |
| 276 | 634 | 5/545 | 245 | 433–793 | continuo/ID |
| 280 | 100 | 454/545 | 6 | 0–1000 | categorico |
| 284 | 100 | 254/545 | 7 | 0–1000 | categorico |
| 288 | 125 | 124/545 | 6 | 0–1000 | categorico |
| 292 | 125 | 115/545 | 7 | 0–1000 | categorico |
| 296 | 100 | 289/545 | 6 | 0–1000 | categorico |
| 300 | 50 | 103/545 | 6 | 0–1000 | categorico |
| 304 | 50 | 110/545 | 6 | 0–1000 | categorico |
| 308 | 100 | 539/545 | 2 | 50–100 | categorico |
| 312 | 100 | 456/545 | 5 | 0–999 | categorico |
| 316 | 100 | 544/545 | 2 | 50–100 | categorico |
| 320 | 125 | 24/545 | 4 | 0–125 | categorico |
| 324 | 50 | 54/545 | 5 | 0–999 | categorico |
| 328 | 100 | 455/545 | 4 | 0–125 | categorico |
| 332 | 100 | 469/545 | 4 | 0–125 | categorico |
| 336 | 100 | 545/545 | 1 | 100–100 | categorico |
| 340 | 100 | 544/545 | 2 | 50–100 | categorico |
| 344 | 100 | 542/545 | 3 | 50–150 | categorico |
| 348 | 100 | 545/545 | 1 | 100–100 | categorico |
| 352 | 100 | 545/545 | 1 | 100–100 | categorico |
| 356 | 100 | 540/545 | 3 | 50–125 | categorico |
| 360 | 125 | 28/545 | 4 | 0–125 | categorico |
| 364 | 100 | 545/545 | 1 | 100–100 | categorico |
| 368 | 100 | 545/545 | 1 | 100–100 | categorico |
| 372 | 100 | 545/545 | 1 | 100–100 | categorico |
| 376 | 100 | 545/545 | 1 | 100–100 | categorico |
| 380 | 100 | 545/545 | 1 | 100–100 | categorico |
| 384 | 100 | 545/545 | 1 | 100–100 | categorico |
| 388 | 100 | 545/545 | 1 | 100–100 | categorico |
| 392 | 0 | 223/545 | 14 | -6–7 | categorico |
| 396 | 3 | 38/545 | 15 | -6–8 | categorico |
| 400 | -4 | 22/545 | 15 | -7–7 | categorico |
| 404 | 0 | 319/545 | 16 | -7–8 | categorico |
| 408 | 0 | 320/545 | 15 | -7–8 | categorico |
| 412 | 2 | 38/545 | 16 | -8–8 | categorico |
| 416 | 0 | 313/545 | 15 | -7–9 | categorico |
| 420 | 0 | 396/545 | 13 | -5–7 | categorico |
| 424 | 0 | 323/545 | 15 | -6–9 | categorico |
| 428 | 1 | 105/545 | 11 | -4–6 | categorico |
| 432 | 0 | 294/545 | 13 | -6–6 | categorico |
| 436 | 0 | 295/545 | 13 | -6–6 | categorico |
| 440 | 0 | 543/545 | 3 | 0–512 | categorico |
| 444 | 0 | 545/545 | 1 | 0–0 | categorico |
| 448 | 31 | 39/545 | 7 | 6–120 | categorico |
| 452 | 39 | 4/545 | 49 | 0–171 | continuo/ID |
| 456 | 31 | 39/545 | 7 | 6–141 | categorico |
| 460 | 39 | 4/545 | 47 | 0–172 | continuo/ID |

## Secao 1 — i32 alinhado, 1046 vs usable (n=545)

| off | 1046 | freq | distintos | min–max | leitura |
|---|---|---|---|---|---|
| 0 | 1046 | 0/545 | 545 | 1–1134 | continuo/ID |
| 4 | 11 | 4/545 | 94 | 1–99 | continuo/ID |
| 8 | 120 | 0/545 | 262 | 42–40000 | continuo/ID |
| 12 | 77 | 1/545 | 200 | 40–9999 | continuo/ID |
| 16 | 8 | 4/545 | 76 | 2–125 | continuo/ID |
| 20 | 12 | 9/545 | 75 | 4–120 | continuo/ID |
| 24 | 12 | 9/545 | 85 | 3–125 | continuo/ID |
| 28 | 11 | 9/545 | 69 | 3–110 | continuo/ID |
| 32 | 8 | 5/545 | 70 | 4–88 | continuo/ID |
| 36 | 65537 | 182/545 | 8 | 0–16842752 | categorico |
| 40 | 256 | 323/545 | 2 | 0–256 | categorico |
| 44 | 16777216 | 511/545 | 5 | 1–33554433 | categorico |
| 48 | 16842753 | 493/545 | 4 | 16777216–16843009 | categorico |
| 52 | 83911168 | 543/545 | 3 | 83896832–83911168 | categorico |
| 56 | 100 | 535/545 | 7 | 50–120 | categorico |
| 60 | 70 | 24/545 | 7 | 50–250 | categorico |
| 64 | 0 | 536/545 | 10 | 0–941 | categorico |
| 68 | 0 | 545/545 | 1 | 0–0 | categorico |
| 72 | 98 | 4/545 | 154 | 0–109350 | continuo/ID |
| 76 | 26 | 4/545 | 123 | 0–40800 | continuo/ID |
| 80 | 2 | 17/545 | 22 | 1–23 | continuo/ID |
| 84 | 55 | 381/545 | 17 | 0–222 | categorico |
| 88 | 0 | 545/545 | 1 | 0–0 | categorico |
| 92 | 0 | 545/545 | 1 | 0–0 | categorico |
| 96 | 0 | 529/545 | 7 | 0–297 | categorico |
| 100 | 1677724170 | 512/545 | 5 | 2570–1678379530 | categorico |
| 104 | 1 | 180/545 | 17 | 0–112 | categorico |
| 108 | 8 | 81/545 | 10 | 0–100 | categorico |
| 112 | 0 | 545/545 | 1 | 0–0 | categorico |
| 116 | 617 | 1/545 | 51 | 0–772 | continuo/ID |
| 120 | 5 | 54/545 | 12 | 0–100 | categorico |
| 124 | 0 | 542/545 | 3 | 0–4232 | categorico |
| 128 | 2 | 4/545 | 157 | 0–779 | continuo/ID |
| 132 | 3 | 164/545 | 6 | 0–100 | categorico |
| 136 | 0 | 539/545 | 4 | 0–4401 | categorico |
| 140 | 1 | 2/545 | 152 | 0–1125 | continuo/ID |
| 144 | 195 | 0/545 | 122 | 0–1102 | continuo/ID |
| 148 | 0 | 396/545 | 97 | 0–1076 | continuo/ID |
| 152 | 0 | 486/545 | 47 | 0–1089 | continuo/ID |
| 156 | 0 | 521/545 | 19 | 0–805 | categorico |
| 160 | 0 | 533/545 | 11 | 0–750 | categorico |
| 164 | 0 | 538/545 | 6 | 0–510 | categorico |
| 168 | 0 | 541/545 | 4 | 0–1108 | categorico |
| 172 | 0 | 545/545 | 1 | 0–0 | categorico |
| 176 | 0 | 545/545 | 1 | 0–0 | categorico |
| 180 | 0 | 545/545 | 1 | 0–0 | categorico |
| 184 | 0 | 545/545 | 1 | 0–0 | categorico |
| 188 | 634 | 2/545 | 197 | 0–789 | continuo/ID |
| 192 | 100 | 495/545 | 8 | 0–1000 | categorico |
| 196 | 100 | 354/545 | 8 | 0–1000 | categorico |
| 200 | 125 | 87/545 | 8 | 0–1000 | categorico |
| 204 | 125 | 83/545 | 9 | 0–1000 | categorico |
| 208 | 100 | 375/545 | 8 | 0–1000 | categorico |
| 212 | 50 | 56/545 | 8 | 0–1000 | categorico |
| 216 | 50 | 64/545 | 8 | 0–1000 | categorico |
| 220 | 100 | 545/545 | 1 | 100–100 | categorico |
| 224 | 100 | 458/545 | 7 | 0–125 | categorico |
| 228 | 100 | 545/545 | 1 | 100–100 | categorico |
| 232 | 125 | 19/545 | 7 | 0–125 | categorico |
| 236 | 50 | 30/545 | 7 | 0–125 | categorico |
| 240 | 100 | 457/545 | 7 | 0–125 | categorico |
| 244 | 100 | 467/545 | 7 | 0–125 | categorico |
| 248 | 100 | 545/545 | 1 | 100–100 | categorico |
| 252 | 100 | 545/545 | 1 | 100–100 | categorico |
| 256 | 100 | 545/545 | 1 | 100–100 | categorico |
| 260 | 100 | 545/545 | 1 | 100–100 | categorico |
| 264 | 100 | 543/545 | 2 | 0–100 | categorico |
| 268 | 100 | 545/545 | 1 | 100–100 | categorico |
| 272 | 125 | 21/545 | 7 | 0–125 | categorico |
| 276 | 100 | 545/545 | 1 | 100–100 | categorico |
| 280 | 100 | 545/545 | 1 | 100–100 | categorico |
| 284 | 100 | 545/545 | 1 | 100–100 | categorico |
| 288 | 100 | 545/545 | 1 | 100–100 | categorico |
| 292 | 100 | 545/545 | 1 | 100–100 | categorico |
| 296 | 100 | 545/545 | 1 | 100–100 | categorico |
| 300 | 100 | 545/545 | 1 | 100–100 | categorico |
| 304 | 0 | 339/545 | 15 | -6–9 | categorico |
| 308 | 3 | 27/545 | 15 | -6–8 | categorico |
| 312 | -4 | 18/545 | 14 | -7–7 | categorico |
| 316 | 0 | 391/545 | 15 | -7–8 | categorico |
| 320 | 0 | 389/545 | 13 | -6–8 | categorico |
| 324 | 2 | 25/545 | 16 | -8–8 | categorico |
| 328 | 0 | 407/545 | 15 | -7–9 | categorico |
| 332 | 0 | 465/545 | 13 | -5–7 | categorico |
| 336 | 0 | 393/545 | 16 | -7–9 | categorico |
| 340 | 1 | 68/545 | 10 | -4–5 | categorico |
| 344 | 0 | 377/545 | 11 | -5–5 | categorico |
| 348 | 0 | 377/545 | 11 | -5–5 | categorico |
| 352 | 3 | 21/545 | 5 | 0–4 | categorico |
| 356 | 325 | 1/545 | 422 | 0–1134 | continuo/ID |
| 360 | 299 | 1/545 | 319 | 0–1133 | continuo/ID |
| 364 | 324 | 2/545 | 313 | 0–1132 | continuo/ID |

## Bytes categoricos (<=20 valores; sec0 vs usable, sec1 vs party-usable) onde 1046 e raro (<5%)

- sec0 byte320=125: 24/545 top=[(100, 448), (50, 50), (125, 24), (0, 23)]
- sec0 byte400=252: 22/545 top=[(0, 308), (253, 36), (251, 35), (3, 33)]
- sec1 byte1=4: 6/337 top=[(0, 200), (1, 96), (3, 32), (4, 6)]
- sec1 byte117=2: 5/337 top=[(0, 326), (2, 5), (1, 4), (3, 2)]
- sec1 byte312=252: 15/337 top=[(0, 193), (251, 26), (3, 22), (253, 22)]
(byte1 = byte alto do ID 1046; byte320/400/312 = afinidade 125 / potencial -4, valores normais.)

i16 categorico unico em 1046: nenhum; campos float plausiveis: nenhum (tudo int/byte; percentuais sao int 0/50/100/125/1000).

## Referencias de 1046

- innate skill 1 = Agi; descricao: '130 Power <skill_elm 0> attack to <skill_tgt>.'; usada por 5 usable (incl. nativos)
- innate skill 195 = Bouncing Claw; descricao: '<skill_minhit>~<skill_maxhit> 65 Power <skill_elm 0> attacks to <skill'; usada por 5 usable (incl. nativos)
- learn skill 97 = Dia; descricao: 'Slight HP recovery to <skill_tgt>.'; usada por 14 usable (incl. nativos)
- learn skill 431 = Light Mana Aid; descricao: 'Recover a little MP after a battle.'; usada por 5 usable (incl. nativos)
- learn skill 67 = Hama; descricao: '140 Power <skill_elm 0> attack to <skill_tgt>. Chance of instakill whe'; usada por 9 usable (incl. nativos)
- inimigo skill 1 = Agi; descricao: '130 Power <skill_elm 0> attack to <skill_tgt>.'; usada por 5 usable (incl. nativos)
- inimigo skill 195 = Bouncing Claw; descricao: '<skill_minhit>~<skill_maxhit> 65 Power <skill_elm 0> attacks to <skill'; usada por 5 usable (incl. nativos)
- trait skill 634 = Fickle Personality; descricao: "While an Omagatoki effect is active, user's attacks with positive skil"; usada por 6 usable (incl. nativos)
- faixa de skill ID em usable: 1–1231; nenhum >1231, nenhum placeholder SkillName. 1046 esta dentro.
- drop sec1@128=2 Chakra Drop (valido; 0=sem drop em 159/338 party-usable)
- sec1@352-364 (count+3 devil IDs): [3, 325, 299, 324] = ['Turdak', 'Yakshini', 'Rakshasa'] — copia exata do Turdak 325 [3, 325, 299, 324] (nele o 1o e ele mesmo; em 38/43 party-usable com count>0 o 1o ID e o proprio). Daphne faz o mesmo com Mokoi 69, Ukobach com Preta 345, Cu Sith com Agathion 44: clone de doador e padrao dos mod com encontro, nao exclusividade da Holawaka.
- sec1@116/120 = 617/5: tambem copia do Turdak; em enc_mod so Holawaka (617) e Daphne (616, copia Mokoi) fogem da faixa 1–52 dos outros 20; em party-usable 617 ocorre em Turdak+1046, 616 em Mokoi+Daphne.
- sec0@448-460 = [31, 39, 31, 39]: igual Turdak/Zhen/Mermaid/Harpy (31/39); bucket 31 tem 40 usable, 452 varia 33–158.

## Consistencia

- afinidades sec0@280-388 == sec1@192-300: True [100, 100, 125, 125, 100, 50, 50, 100, 100, 100, 125, 50, 100, 100, 100, 100, 100, 100, 100, 100, 125, 100, 100, 100, 100, 100, 100, 100]
- potenciais sec0@392-436 == sec1@304-348: True [0, 3, -4, 0, 0, 2, 0, 0, 0, 1, 0, 0]
- trait sec0@276 == sec1@188: True (Stolas diverge 605/579 e presumivelmente funciona)
- nivel/stats sec0 == sec1: Nv11, stats [8, 12, 12, 11, 8]
- exp/dinheiro sec1@72/76 = 98/26 = curva sec3 Nv11 98/26
- raca Holy: campo16=1, byte15=2 — 12/13 Holy usable tem campo16=1 (incl. Gdon 1007, mod com encontro) e byte15=2; Unicorn 131 e Holy Nv11 como ela.
- vizinho mais proximo (bytes iguais sec0+sec1, sem ID): [(746, 44, 'Agathion'), (742, 344, 'Obariyon'), (740, 290, 'Onmoraki')]

## Veredito NKM

Nenhum campo do registro 1046 e outlier categorico, referencia invalida,
zero onde reais tem valor, ou valor fora de faixa. Skills (Agi, Bouncing
Claw, Dia, Light Mana Aid, Hama), trait (Fickle Personality, igual Jack
Frost), afinidades, potenciais, flags byte24=1/campo1=1046, drop, exp e
stats sao todos valores que nativos e mod-com-encontro usam. Os unicos
pontos 'copiados de doador' (sec1@116=617, sec1@352 lista do Turdak,
448/452=31/39) tem paralelo direto na Daphne (copia Mokoi) e em
Ukobach/Cu Sith. Se Daphne/Hannya funcionam em batalha, o NKM da
Holawaka nao explica o dummy: a falha de criacao esta fora desta tabela
(modelo/ator, DevilUIGraphics, AI/talk script, registro do ID em outra
tabela do pak pai). Se Daphne tambem cair no dummy, o suspeito comum
passa a ser sec1@116>600 + lista sec1@352 de doador — testar Daphne e
Ukobach em batalha discrimina isso de graca.

