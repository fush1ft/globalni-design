# Postmodernismus (Memphis, New Wave)

| | |
|---|---|
| Období | 1970–1990 |
| Původ | Reakce na modernismus; Memphis Group (Milán 1981), Weingart (Basilej) |
| Artboard | `../../project/07-postmodernismus.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Rozbít pravidla modernismu. Smazat hranici mezi vysokým a nízkým uměním, přijmout složitost, rozpor a rozmanitost.

## Charakteristiky podle Looka (zdroj, přesně)
- Eklektická typografie: mix řezů, velikostí, natočení, mimo mřížku
- Hravost a ironie, překvapení
- Parodie: míchání historických stylů a forem

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display-1 | Rubik Mono One | 400, verzálky | Arial Black, sans-serif |
| display-2 | Playfair Display | 700 italic (klasická citace) | Bodoni, serif |
| display-3 | Space Mono | 700, inverzně na černém štítku | Courier New, monospace |
| body | Work Sans | 400/600 | sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Rubik+Mono+One&family=Playfair+Display:ital,wght@1,700&family=Space+Mono:wght@400;700&family=Work+Sans:wght@400;600&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-cream` | `#FFF6E9` | pozadí |
| `--color-pink` | `#FF8FB8` | plochy, šrafy |
| `--color-cyan` | `#2EC4D6` | plochy |
| `--color-yellow` | `#FFD447` | plochy, štítky |
| `--color-violet` | `#7B61FF` | klikyháky, kurzíva |
| `--color-ink` | `#111111` | obrysy 3–4 px, cikcak, text |

## Layout a kompozice
- Rozbitá mřížka: prvky natočené (±3–12°), překrývající se.
- Každé slovo nadpisu jiným písmem a velikostí.
- Pastelové plochy s černým obrysem.
- Rozházené konfety drobných tvarů po ploše.

## Motivy
- Klikyháky (squiggle), cikcak, terrazzo tečky, šrafované kruhy.
- Geometrické tvary jako hračky: kužel, krychle, trojúhelník.
- Citace klasiky s nadsázkou.

## Povrch
- Textura: Šrafy (repeating-linear-gradient), terrazzo, laminátové vzory.
- Radius: 0 nebo 50 % (mix)
- Rámeček: 3–4px solid #111111
- Stín: none

## Pohyb
Hravé: poskakování (`elastic.out`), rotace tvarů, prvky se rozletí a složí (GSAP Flip).

## Ano
- Míchat 3 písma v jednom nadpisu.
- Pastely + černá linka.
- Prvky natočit a nechat překrývat.

## Ne
- Pravidelnou mřížku a symetrii.
- Tmavé, luxusní palety.
- Brát se vážně.

## Kdy použít
- Kreativní studia, akce, móda pro mladé, hračky, kavárny, hudba, kampaně s humorem.

## Kdy nepoužít
- Konzervativní obory, dlouhé čtení, data.

## Ikonické příklady
- Memphis Group (Ettore Sottsass, 1981)
- Wolfgang Weingart: New Wave / Swiss Punk
- Tibor Kalman / M&Co: Remain in Light, časopis Colors

## Assety (`assets/`)
- `assets/squiggle.svg`
- `assets/zigzag.svg`
- `assets/terrazzo-tile.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://www.manypixels.co/blog/post/graphic-design-styles
