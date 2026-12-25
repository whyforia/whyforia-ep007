# CLAUDE.md — Whyforia ep. 007 (Your Phone Is Destroying Your Life)

Regulile generale, vocea, uneltele și istoricul: `whyforia/whyforia-core`, `CLAUDE.md` (sursa de adevăr). Aici: deciziile episodului.

## 0. Episodul
| | |
|---|---|
| Subiect (proprietarul, 17 dec 2026) | video lung în formatul „viața trece pe lângă el”: Dan pe telefon din 2026 până în 2080, cu cifre reale pe fiecare deceniu |
| Research | `research/ep007-topic.md` |
| Titlu (ales de proprietar, 17 dec 2026, 22:48) | **Your Phone Is Destroying Your Life. Here's the Whole Timeline.** |
| Thumbnail (proprietarul, 17 dec 2026, 22:55) | **A „“JUST ONE MORE.””** — Dan bătrân + telefonul „SCREEN TIME · 8 YEARS” (`thumbnails/sketch/ep007_thumb_A_screen_time.png`); cifra = Sensor Tower 3,6 h/zi × 56 de ani |
| Fapte | `research/ep007-facts.md` |
| Script | `episodes/007-your-phone-is-destroying-your-life.md` (v3, ~1.300 de cuvinte) |
| Personaje | Dan și Maya (Maya cu părul vizibil, coadă castanie), versiunile îmbătrânite, fiica, mama |

## Jurnal
| Data | Ce |
|---|---|
| 2026-12-17 | Repo pornit; research de cerere + sugestii de căutare; titlul ales; 3 schițe de thumbnail |
| 2026-12-17 | Thumbnail ales: **A „“JUST ONE MORE.””** (recomandarea din research), Dan bătrân (`hair_style="old"` nou în kit02) + telefonul cu „SCREEN TIME 3H 36M · 8 YEARS”. Fișa de fapte, prima trecere: `research/ep007-facts.md` (S1–S7) |
| 2026-12-17 | Script v3 (draft → cronologie și fapte → retenție + lungime): Dan 24→80 (2026–2082), 7 capitole, ~1.300 de cuvinte |
| 2026-12-17 | Vocea: 3 dube pe tot scriptul (v1/v2/v3), QA pe două modele, cea mai clară variantă per replică (`sound/ep007/picks.json` → `voice-tests:lines/ep007-best`); personajele cu voci proprii (Maya: Savannah, mama/fiica: Imogen, Dan: Wyatt). Primul mix ieșea 7:31 (sub 8 min) → +7 replici fără cifre noi (a5b, b6b, d4d, d7b, e8b, g4b, h4b) și pauza de bază 0,8 s: **mix ~8:18** |
| 2026-12-18 | Grafică: `scenes_ep007.py` (~150 de desene), toate cadrele ≤ 4,9 s, 0 reframe-uri; ștampila de capitol se desenează ultima (era acoperită de fundal), data trece în dreapta sus când apare capitolul; audit_frames: 0 erori (SCALE rămas = copii lângă adulți, intenționat); audit_text_boxes corectat |
| 2026-12-18 | Mix 8:18 (−14 LUFS, LRA 2,5). **1080p: Release `ep007-render-1`** (+ 720p). ASR pe mix (medium.en): doar cifre scrise altfel. Subtitrare EN `episodes/publish/007-captions-en.srt` (198 de replici, cifrele ca cifre), pachetul `episodes/publish/007-youtube.md`. 4K așteaptă acordul proprietarului |

| 2026-12-18 | **4K: Release `ep007-render-2`** (`whyforia_ep007_scale2.mp4`). Proprietarul: se urcă unlisted (nu-i place episodul; urmează ep. 008 pe GTA 6) |
| 2026-12-18 | **Upload pe YouTube (13:39–13:45):** video `bWCObk3jVIw` (https://youtu.be/bWCObk3jVIw, 4K `ep007-render-2`, urcat de proprietar), **unlisted** (se activează după procesare). Completat: titlu, descriere (capitole + surse), thumbnail „JUST ONE MORE.” (fără A/B), 15 tag-uri, playlist „Gen Z, Explained”, nu e pentru copii, fără promovare plătită, AI use = Yes, locuri/concepte automate oprite, Education + English (UK), ecran de final 7:58–8:18 (abonare + ep. 004 jos la mijloc, sub săgeata galbenă), subtitrare EN publicată. Rămân: cele 14 limbi |
| 2026-12-18 | **Thumbnail nou (proprietarul, 13:43–13:46): B „JUST ONE MORE.”** — fețele detaliate din ep. 008 (people08): Dan 24 (2026) zâmbind cu telefonul → săgeată „8 YEARS” → Dan 80 (2082) șocat, același telefon ținut în mână, cu ecranul Screen Time (`thumbnails/make_ep007_v2_faces.py`, `VAR=B` → `thumbnails/v2/ep007_thumb_v2_B`); varianta A (Dan bătrân + ecran mărit) nealeasă. Pus și salvat pe `bWCObk3jVIw`, fără A/B; video unlisted (verificat după reîncărcare) |
| 2026-12-25 | Ep. 007 trecut pe **public** de proprietar. **Titlu și thumbnail noi (proprietarul, 16:33):** „8 YEARS | An Animated Short Film” (formatul care merge acum: DISCIPLINE 7,8M, 1 MINUTE 1,5M, DOPAMINE 709k; titlurile cu „phone addiction” au zeci–sute de vizualizări) + thumbnail C: fața lui Dan împărțită 24 | 80, luminată de telefon, noapte, fără niciun text (`thumbnails/make_ep007_v3_night.py` → `v3/ep007_thumb_v3_C_final.jpg`). „8 YEARS” = 3,6 h/zi (Sensor Tower) × 56 de ani, spus în replicile a5 și g6. Salvate pe `bWCObk3jVIw`, verificat după reîncărcare |
| 2026-12-25 | **Thumbnail nou pus (proprietarul, 21:47, fără A/B):** G „“SHE'S WALKING!””: Dan în prim-plan cu ochii în telefon (neutru), în spate fetița face primii pași spre el, Maya arată spre ea încântată (`thumbnails/make_ep007_v5.py` → `thumbnails/final/ep007_thumb_final_G.jpg`, 1280x720, verificat la 480/360/246/168 px). Motiv: „8 YEARS” cu fața împărțită C avea CTR 1,9% la 321 de afișări. Lecții (refăcut de 9 ori la cererea proprietarului): personaje întregi din distribuția ep. 008, nu busturi late; nimeni „așezat” din față (pare în picioare); mâini cu degete reale (`hand`, `person_arms`); brațe aproape drepte când arată; bebeluș cu corp de bebeluș, brațe din câte un umăr; nimic în aer (lampa pe podea) |
