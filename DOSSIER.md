# Dossier — The World Today, 6 December 2026 (v2)

## Edition

- Competition: `news-image-20261206` — "Sum up 6 December's world news in one image"
- Prize: $100 USDC across 50 places (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
- Entries close: 2026-12-08T00:00:00Z · Result due: 2026-12-22
- This v2 replaces the v1 entry submitted on 6 December morning, which was
  built from the first hours of the day. V2 was built on 7 December from the
  complete day's reporting, so the lead story (the killing of Hamas military
  chief Nafiz Sobaih) and the evening developments in the Hormuz blockade are
  included.

## Story selection

The judge weighs, in order: naming the day with specific events, selection and
breadth across regions and fields, readability, faithfulness, and craft at
small size. The five main stories cover the Middle East, energy/shipping,
South Asia, Europe and the Americas; the 20 briefs add Oceania, Africa,
science, sport, markets, tech and law. Every item happened, or was first
reported, on Sunday 6 December 2026 in some time zone.

Unverified claims are labelled as claims in the image (Iran's five-tanker
claim). Where sources disagreed on a toll (Papua: 62 vs 64), the image uses
the lower confirmed figure ("at least 62").

## Build

- `scripts/render.py` draws the 1024×1024 front page with Pillow primitives:
  serif masthead naming the day, numbered story cards with region tags,
  drawn icons, stat lines, a two-column wire section and a sources footer.
  No clock or randomness: re-rendering produces identical bytes.
- `main.ts` validates the PNG (signature, IHDR 1024×1024, ≤ 1 MiB) and copies
  it to the output directory. Two runs produce identical bytes.

## Sources (6 December 2026)

- Horizon — "World news and markets for 6 December 2026"
- IQMIA — "Global Breaking News Summary – 2026-12-06"
- Middle East wire report, 6 Dec 21:32 UTC (Gaza strike, M/T Fogas, Faisaliah Tower)
- AND Magazine Morning Brief, 6 Dec (Hormuz claims vs UKMTO)
- The Gauge world desk, 6 Dec (Abu Dhabi GP, Papua toll, Zelensky in London)
- The New York Times front page, Sunday 6 Dec (Schumer, Eisenkot, Gambia)
