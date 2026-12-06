# EARTH IN FOCUS — 5 December 2026 (v5)

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Bibulliez/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Bibulliez/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026,
for the [make.fun](https://make.fun/bounty/news-image-20261205) bounty "Sum up 5 December's world news in one image".

## v5 — what changed vs v4 (2026-12-06, after Bibul's review)

Bibul's two orders: (1) SHARPNESS — "BUAT LEBIH JELAS YA, RESOLUSI
TERTINGGI YG BISA KM BUAT LAH." Honest answer: the contest caps the
final image at 1024×1024 px and 1 MB, so the final size stays
1024×1024 — it cannot be bigger. What CAN be maximised is sharpness
inside 1024×1024. v4 ALREADY rendered at 4x supersampling (4096×4096,
Lanczos downscale). v5 adds: a mild unsharp mask after the downscale
(radius 1.2, 55%, threshold 2) plus a thicker map neatline (2 → 3),
so edges and small text stay crisp at 1024. (2) MAP LEGEND — Bibul
asked whether the map legend is complete. Audit vs the 8 standard
map elements: v4 had title MISSING (the page header is not a map
title), legend PARTIAL (colours listed, but dot-colour meaning, the
dashed Equator and the inset box were unexplained), scale YES,
compass YES, graticule YES, date only in the page header (not with
the map), source YES, neatline YES. v5 completes all 8: the legend
strip now starts with a proper map title "WORLD MAP — 5 DEC 2026
(UTC)"; a second line explains dot colour = category, dashed line =
Equator, dashed box = area enlarged in the inset, N arrow = north,
and the offshore 06 dot; the inset's coverage area (lon 25–67, lat
12–38) is now drawn as a dashed box on the main map itself. To make
room for the third legend line, the map lat range is trimmed slightly
(76/-54 → 72/-52, MH 195 → 187) and the stats strip moves up 4 px;
hero panels and all spacing below stay exactly as in v4.
Fixes found while verifying v5 (all measured, not guessed): legend
line 2 was 1001 px wide — it ran 9 px off the right edge — shortened
to 858 px; the inset title "MIDDLE EAST — CLOSER LOOK" was 136 px in
a 135 px box, so the K was clipped — retitled "MIDDLE EAST —
CLOSE-UP" (118 px); the inset "REKO DIQ" label was centred at x=121
and clipped at the inset edge — moved to x=110; the "What Changed
Today" third row stuck 4 px below its box after the map shrank —
rows tightened to 13 px spacing starting 2 px lower; the AFRICA label
first moved to (20E, 8N) and collided with the FUJAIRAH label, then
moved to (8E, 12N) — clear of the label and of the Equator dashes.
Content UNCHANGED from v4: same 32 stories, same facts and numbers.
- **Image:** `entry.png` — 1024×1024, RGB, 793,359 bytes, MD5
  `184777adc2886281c2d3d253eedfec59`, SHA-256
  `10e9ad2c862a83a528fac73e7c0d8b4319e5cc5df945994afc11339d34946e59`
  (verified identical on two runs).

## v4 — what changed vs v3 (2026-12-06, after Bibul's review)

Bibul's three orders: (1) SPACING — "BERIKAN JARAK PADA SETIAP GAMBAR
ATAU TULISAN! AKU GAMAU KELIATAN ADA YANG NUMPUK SEDIKIT PUN."
Panel gaps 8 → 10, panel inner padding 7–8 → 10–12, ALSO list leading
12 → 13 with the font capped at 11, footer split into 4 lines that
all fit (the merged labels/sources line was 1125 px wide and ran off
the right edge in the first v4 draft — measured, then split). Stats
ref numbers moved away from the big numbers. Map labels re-placed so
none touches a dot, a coastline, the equator line, or another label.
(2) ILLUSTRATIONS — all 8 main-panel illustrations redrawn as
detailed editorial scenes in one consistent style (Kyiv dam now
readable, F-16 with wing/tail/canopy/contrail + rescue boat, tanker
with deck structures, tunnel arch + bus, ballot box + marble tray,
podium + speaker silhouette + flags, sailboat). No graphic victims,
no unverified detail. (3) MAP AUDIT — every dot re-checked vs true
lat/lon (Hormuz 26.5N 56.5E, Kyiv 50.45N 30.52E, Fujian 26.0N 118.0E,
Reko Diq 29.05N 62.03E, Fujairah offshore 25.2N 56.6E, Washington
38.9N -77.0W, Tunis 36.8N 10.2E, Banjul 13.45N -16.58W). Fixes:
SOUTH AMERICA label onto Brazil land (was over the Atlantic), EUROPE
moved clear of the KYIV/TUNIS labels, TUNIS label now left of its dot,
WASHINGTON label below its dot, FUJAIRAH label left of its dot (was
colliding with INDIAN OCEAN), INDIAN OCEAN moved south, inset
narrowed to 140 px so it no longer covers South America's west coast,
scale-bar numbers separated, graticule labels got white halos.
Content UNCHANGED from v3: same 32 stories, same facts and numbers.
- **Image:** `entry.png` — 1024×1024, RGB, 768,960 bytes, MD5
  `7609cf8ce1f81a0c9d2d6a84aa98405b`, SHA-256
  `e4ce4448c3481e508405fb247b88a0dcec2c0a2c887f2ef7be32c98ca6c58f40`
  (verified identical on two runs).
- **Fonts:** `fonts/DejaVuSans-Oblique.ttf` is bundled because this VM's
  system fonts lost DejaVuSans-Oblique.ttf (downloaded once from the
  official DejaVu 2.37 release tarball); `build_image.py` prefers the
  bundled copy and falls back to the system font. The build stays
  offline and deterministic.


One image summing up the world's news of Saturday 5 December 2026,
for the make.fun bounty "Sum up 5 December's world news in one image".

- **Image:** `entry.png` — 1024×1024, RGB, < 1 MiB.
- **Program:** `main.py` — offline, no network. It copies the bundled
  `entry.png` to `/output/entry.png`. Run it twice: the SHA-256 is
  identical both times (deterministic, as the bounty requires).
- **Generator:** `build_image.py` — draws the whole image with PIL, so
  every glyph is exact (no AI-image typos). Map data:
  `world_countries.geojson` (Natural Earth 110m admin-0 countries,
  stripped to name + continent, coordinates rounded to 2 decimals;
  source: https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson).
- **Licence:** MIT (`LICENSE`).

## Date rule (printed on the image)

> WHAT COUNTS AS 5 DEC: stories reported or developed on 5 Dec 2026
> (UTC). NEW = happened 5 Dec. UPDATE = earlier event with a 5 Dec
> development.

v2's claim "Every story above is dated 5 Dec 2026" was wrong and is
deleted. Several big stories happened on 3–4 Dec but DEVELOPED on
5 Dec (new toll, siege ending, execution carried out, rescue, polls
opening); they are labelled UPDATE, not NEW.

## Validity labels (printed on the image)

- OFFICIAL = from the authority involved (e.g. UKMTO, US Army,
  Pakistan government, IEC).
- REPORTED = reported by news outlets.
- CLAIM = one party's claim, unverified (item 29, Tehran).
- CONFIRMED is deliberately NOT used: two outlets quoting the same
  first source are not two independent verifications.

## Main stories (01–08) — each re-verified 2026-12-06

| # | Story | Status | Source |
|---|-------|--------|--------|
| 01 | F-16 down in Strait of Hormuz — pilot rescued by a drone boat; cause still under investigation | UPDATE (crashed 4 Dec) | Reuters / US CENTCOM |
| 02 | Missiles hit Kyiv and Kaniv dam — 12+ killed across Ukraine overnight (not all in Kyiv) | UPDATE • ONGOING | Reuters |
| 03 | Tunnel truck fire, Fujian — 26 killed, all bus passengers; fire started late 4 Dec local, toll reported 5 Dec | UPDATE | CCTV / Reuters / Xinhua |
| 04 | Gambia votes for president — 7 candidates, Barrow seeks third term, marble voting | NEW | Reuters / IEC |
| 05 | Reko Diq mine siege ends — 8 hostages killed incl. 3 foreign workers (1 Australian, 2 South Africans); ~30 taken | UPDATE | Pakistan govt / AP / CNN / Al Jazeera |
| 06 | Tanker hit 18 nm east of Fujairah, 04:56 UTC — fire out, all crew safe | NEW | UKMTO Warning 231-26 |
| 07 | Waltz named press secretary — post vacant since October, starts 1 Jan 2027 | NEW | Reuters / CNN / WSJ |
| 08 | Boat sinks off Tunisia — 23 dead incl. 4 children, 14 rescued off Chebba | UPDATE (sank 4 Dec) | Reuters / AFP |

## Corrections vs v2 (all verified against Reuters / AP / official sources)

- F-16: was implied NEW — now UPDATE, crashed 4 Dec, cause unknown.
- Kyiv: "2 killed" was the 4 Dec evening attack — now "12+ killed
  across Ukraine" (Reuters, overnight attacks to 5 Dec), never
  attributed all to Kyiv; Kaniv hydroelectric dam added.
- Reko Diq: was "30 hostages" with no outcome — now siege ended,
  8 hostages dead incl. 3 foreigners.
- Sarov blast (5 killed, reported 4 Dec, event 3 Dec): REMOVED —
  no substantive 5 Dec UTC development. Replaced by the Gambia
  presidential vote (panel 04).
- Tunisia: was labelled NEW — now UPDATE (boat sank 4 Dec).
- John Bolton: sentenced 4 Dec — REMOVED from What Changed Today
  and from the story list (no 5 Dec development).
- Fujairah: now exact — UKMTO 04:56 UTC, 18 nautical miles east of
  Fujairah, all crew safe; also a fourth tanker hit at anchor the
  same day (item 13, 3 crew in hospital).
- Nidal Hasan: was "scheduled" — now "executed by firing squad,
  1:17 p.m. CT" (US Army confirmed it was carried out 5 Dec).
- Stats strip now varies: Ukraine toll, World Bank $100B goal,
  Gambia's 7 candidates, 100 days since Nepal floods, Fujian 26,
  Reko Diq hostages — not all deaths/conflict.
- Region counts fixed: Middle East 7, Asia 6, Americas 10,
  Europe 4, Africa 3, World 2 = 32 (v3 first build printed
  "Americas 11", which summed to 33 — corrected).
- Global Connections is now a network diagram (nodes + links):
  A = same sea route (01–06–09–30), B = same war (02–20),
  C = claim vs account (01–29, dashed = contested). Links show
  relation, NOT proof of cause. Belgium's coalition talks (23)
  are NOT linked to Ukraine.
- Timeline uses only verified UTC times (04:56 Fujairah, 08:00
  Gambia polls, 19:17 Hasan execution). No estimated
  Early/Midday/Evening split.
- What to Watch Next lists concrete developments (Gambia results
  due 6 Dec; UKMTO caution to ships; Kaniv dam / Kyiv power
  repairs), not general questions.

## Short stories (09–32) — sources

- Individually re-verified in v3: 09 Riyadh / coalition response
  (Reuters), 10 Plateau, Nigeria (Reuters), 11 Nepal 100 days
  (IOM / AP), 12 Hasan execution (US Army), 13 fourth Fujairah
  tanker (UKMTO), 14 World Bank $100B (Reuters), 32 Brent crude
  $91.63 (Reuters / WSJ).
- The rest (15 MI6, 16 Doha Forum, 17 Machado convoy, 18 John
  Wayne forest, 19 China–Russia rail, 20 Paris & London, 21 Havana
  leaflets, 22 Argentina OECD, 23 Brussels, 24 agency hacks,
  25 India El Niño, 26 Southern US tornado, 27 markets,
  28 Mangione, 29 Tehran claim, 30 Red Sea, 31 Colorado storm)
  are carried from the v1 research briefs (Reuters, AFP, BBC, NYT,
  TRT World, CCTV, Horizon, Open Chronicle, 5 Dec 2026 briefs) and
  were NOT individually re-verified in v3. On the image they are
  tagged "(wire reports)" and this is stated here honestly.
  Item 29 is tagged [CLAIM] on the image.
- Dropped from v1/v2 to keep short-story text readable: the Reko
  Diq duplicate ("three foreign nationals killed at mine site",
  merged into panel 05), Malang school bullying, Nazareth
  Christmas hopes, post-quantum crypto panic, 202 ransomware
  claims (unverified / soft items). Total reduced 36 → 32 so the
  text stays readable — readability beats count.
- The Trump $1.5T defence-budget push was checked and REMOVED:
  it was a 2–4 Dec story, not a 5 Dec development.

## Design (v3, after Bibul's editorial direction)

- Premium editorial news-magazine + geospatial atlas, not a
  dashboard: 3 hero panels (02 Ukraine, 05 Reko Diq, 06 Fujairah)
  with full-width scene illustrations drawn for the event itself
  (dam + missile streaks, mine headframe, tanker + impact);
  5 supporting panels with the same treatment (jet + rescue boat,
  tunnel cross-section, ballot box, podium, boat).
- Map is an index, not the page: real Natural Earth 110m data,
  equirectangular projection, dots from true lat/lon, Reko Diq at
  29.08N 62.05E, Fujairah dot offshore (25.2N 56.6E, 18 nm east)
  with a leader line, Middle East inset that does NOT cover
  South America, compass, scale bar (true at equator), legend,
  projection + basemap source named.
- No graphic depiction of victims; no unverified detail drawn.

## Verification done

- `python3 main.py` run twice → identical SHA-256 (see below).
- Image opened and read at full size and zoomed (header/stats,
  map, Global Connections diagram, hero + supporting panels,
  ALSO TODAY, footer). Fixed during checks: clipped supporting
  headlines, overflowing ALSO lines, legend line overlapping the
  What Changed Today note, footer line cut by the image edge,
  "SOUTH AMERICA" label hidden behind the inset, "BANJUL" label
  sitting on the equator line, region-count arithmetic.

## Remaining gaps (honest)

- Natural Earth 110m coastlines are coarse at close zoom; no
  country-name labels on the map; scale bar is true only at the
  equator.
- The 17 short stories listed above as "wire reports" were not
  individually re-verified in v3 (see above).
- The Nepal flood death toll is deliberately NOT printed: sources
  conflict (AP 4,027; Plan International >5,000; Save the
  Children >5,300). Only the safe IOM figure is used: 100 days,
  2,700 still displaced.
- The Plateau, Nigeria toll uses the Reuters-confirmed "at least
  30"; a later same-day update said 62 from a single youth-group
  source and was not used.
- Illustrations are schematic vector scenes, not photographs;
  the jet and podium scenes are the most abstract.

## Files

- `entry.png` — the submission image
- `main.py` — deterministic entry point (offline)
- `build_image.py` — PIL generator (offline, local fonts/data)
- `world_countries.geojson` — map data (Natural Earth 110m)
- `README.md` — this file
- `LICENSE` — MIT

Submitted to the make.fun bounty "Sum up 5 December's world news in one image"
(https://make.fun/bounty/news-image-20261205) from the public repo
https://github.com/Bibulliez/news-image-20261205. Bounty deadline:
Monday 7 December 2026, 07:00 WIB.
