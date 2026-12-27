# Švýcarský styl (International Typographic Style)

| | |
|---|---|
| Období | 1950–1970 |
| Původ | Švýcarsko: Basilej, Curych (Müller-Brockmann, Armin Hofmann, Max Miedinger) |
| Artboard | `../../project/05-swiss.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Čistota, čitelnost, objektivita. Univerzální grafický jazyk postavený na mřížce a bezpatkovém písmu.

## Charakteristiky podle Looka (zdroj, přesně)
- Přísná mřížka pro text i obraz
- Bezpatkové písmo (Helvetica vznikla 1957 ve Švýcarsku)
- Objektivní, nepřikrášlená fotografie
- Asymetrický, dynamický, ale vyvážený layout

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Inter | 800, tracking −4 až −5 %, malá písmena nebo věty | Helvetica Neue, Helvetica, Arial, sans-serif |
| body | Inter | 400/500, 13–15 px, zarovnání vlevo, pravý okraj volný | Helvetica, sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-white` | `#FFFFFF` | pozadí |
| `--color-ink` | `#111111` | text, plochy |
| `--color-red` | `#E30613` | jediný akcent (švýcarská červená) |
| `--color-grey` | `#8C8C8C` | sekundární |

## Layout a kompozice
- Modulární mřížka (6 nebo 12 sloupců, mezera 16–24 px); VŠE sedí na sloupcích.
- Zarovnání vlevo, pravý okraj volný (flush-left, ragged-right), nikdy do bloku.
- Velké číslice a nadpisy jako grafický prvek.
- Asymetrie: těžiště mimo střed, velké bílé plochy.

## Motivy
- Soustředné kruhy a oblouky (Müller-Brockmann, Musica Viva).
- Fotografie v ořezu, ne ilustrace.
- Silné vodorovné linky jako dělítka.

## Povrch
- Textura: Žádné.
- Radius: 0
- Rámeček: 4px solid #111111 (dělítka)
- Stín: none

## Pohyb
Přesné: prvky se posouvají po mřížce, `power2.inOut`, žádné odrazy ani rotace.

## Ano
- Nejdřív postavit mřížku, pak sázet.
- Jeden grotesk, kontrast velikostí místo řezů.
- Hodně bílého místa.

## Ne
- Centrování, zarovnání do bloku.
- Dekorace, ornament, ilustrace.
- Víc než jedna akcentní barva.

## Kdy použít
- Firemní identity, kultura (koncerty, muzea), wayfinding, informační design, editorial, webové aplikace.

## Kdy nepoužít
- Kde je třeba emoce a hravost na první dobrou (dětské, festivaly).

## Ikonické příklady
- Písmo Helvetica (Miedinger & Hoffmann, 1957)
- Josef Müller-Brockmann: plakát Beethoven
- Plakáty Švýcarské centrály cestovního ruchu

## Assety (`assets/`)
- `assets/grid-6col.svg`
- `assets/circles.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://wikipedia.com/wiki/Swiss_Style_(design)
