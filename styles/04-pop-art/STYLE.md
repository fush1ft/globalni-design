# Pop Art

| | |
|---|---|
| Období | 1950–1970 |
| Původ | Británie (50. léta) → USA (Warhol, Lichtenstein) |
| Artboard | `../../project/04-pop-art.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Masová kultura jako vysoké umění. Reklama, komiks a obyčejné zboží s ironií a nadsázkou; umění pro každého.

## Charakteristiky podle Looka (zdroj, přesně)
- Křiklavé, kontrastní barvy, které vyvolají emoce
- Obrazy masové kultury: TV, reklama, komiks, zboží
- Ironie, satira, parodie
- Jednoduché, odvážné linie a tvary

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Bangers | 400, verzálky, černý obrys 2–3 px + tvrdý stín 6 px | Impact, Comic Sans MS, sans-serif |
| body | Archivo | 500/800 | Arial Black, sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Bangers&family=Archivo:wght@500;800&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-yellow` | `#FFE100` | pozadí |
| `--color-red` | `#E8202A` | nadpisy, akcent |
| `--color-magenta` | `#FF2E88` | plochy |
| `--color-cyan` | `#00AEEF` | plochy, Ben-Day tečky |
| `--color-ink` | `#111111` | obrysy 4–5 px, stíny |
| `--color-white` | `#FFFFFF` | bubliny, karty |

## Layout a kompozice
- Komiksové panely s tlustým černým rámem.
- Warholova mřížka: jeden motiv opakovaný 2×2 nebo 3×3 v různých barvách.
- Tvrdé offsetové stíny (5–10 px, bez rozmazání).
- Prvky mírně natočené (±3°) pro dynamiku.

## Motivy
- Ben-Day tečky (rastr) jako výplň.
- Výbuchy „BUM!“, „POW!“ (hvězdicový polygon).
- Řečové bubliny, konzervy, lahve, portréty v neonových barvách.

## Povrch
- Textura: Rastr Ben-Day teček, posunutý soutisk (misregistration).
- Radius: 0 (bubliny 22 px)
- Rámeček: 4px solid #111111
- Stín: 5px 5px 0 #111111

## Pohyb
Úderné: scale z 0,6 na 1 s přestřelením (`back.out(2)`), krátké otřesy, nápisy vyskočí.

## Ano
- Tlustý černý obrys u všeho.
- Základní sytá paleta + černá a bílá.
- Humor a nadsázka v textech.

## Ne
- Jemné přechody, tenké linky, tlumené barvy.
- Seriózní, korporátní tón.

## Kdy použít
- Food & drink, merch, akce pro mladé, hudba, kampaně s humorem, sociální sítě.

## Kdy nepoužít
- Banky, zdravotnictví, luxus (pokud nejde o ironii).

## Ikonické příklady
- Andy Warhol: Campbellovy polévky, Marilyn
- Roy Lichtenstein: komiksové obrazy s Ben-Day tečkami
- Beatles: Revolver, Sgt. Pepper's

## Assety (`assets/`)
- `assets/burst.svg`
- `assets/ben-day-tile.svg`
- `assets/speech-bubble.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://www.manypixels.co/blog/post/graphic-design-styles
