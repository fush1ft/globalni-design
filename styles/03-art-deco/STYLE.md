# Art Deco

| | |
|---|---|
| Období | 1920–1939 (vrchol 20. léta) |
| Původ | Francie, Paříž (výstava 1925) → celý svět |
| Artboard | `../../project/03-art-deco.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Luxus, glamour a optimismus „bouřlivých dvacátých“. Geometrie strojového věku místo rostlinné secese.

## Charakteristiky podle Looka (zdroj, přesně)
- Odvážné geometrické tvary: trojúhelníky, obdélníky, cikcak
- Bohaté, hluboké a syté barvy
- Luxus: lesk, kovové barvy (zlato, stříbro), okázalé motivy
- Symetrie, řád a harmonie

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Limelight | 400, VERZÁLKY, prostrkání 4–8 px | Broadway, Poiret One, serif |
| accent | Poiret One | 400, verzálky, prostrkání 6–8 px, štítky | Josefin Sans, sans-serif |
| body | Josefin Sans | 300/400 | Futura, sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Limelight&family=Poiret+One&family=Josefin+Sans:wght@300;400;600&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-onyx` | `#0F1414` | pozadí |
| `--color-gold` | `#C9A44C` | linky, nadpisy, ornament |
| `--color-teal` | `#1F4A47` | plocha, pozadí obrazu |
| `--color-burgundy` | `#6E1F2A` | druhý akcent |
| `--color-ivory` | `#EFE6CF` | text na tmavém |

## Layout a kompozice
- Přísná středová osa, vše zrcadlově symetrické.
- Dvojitý zlatý rám (border + outline s odsazením).
- Oddělovač: linka – kosočtverec – linka.
- Stupňovité (ziggurat) siluety, vertikální důraz jako mrakodrap.

## Motivy
- Sluneční paprsky z dolního středu.
- Vějíře v rozích, oblouky, cikcak, chevrony.
- Stylizované mrakodrapy (Chrysler Building), lokomotivy, ženské siluety.

## Povrch
- Textura: Kovový lesk naznačený tenkými zlatými linkami; žádný šum.
- Radius: 0 (oblouky jen u motivů)
- Rámeček: 2px solid #C9A44C + outline 1px offset −10px
- Stín: none

## Pohyb
Slavnostní a souměrné: odhalení ze středu ven (clip-path), paprsky se rozvinou. `power2.out`, 0,8–1,2 s.

## Ano
- Zlato na téměř černé nebo petrolejové.
- Symetrie a středové zarovnání všeho.
- Verzálky s velkým prostrkáním.

## Ne
- Asymetrické layouty.
- Pastely nebo neonové barvy.
- Zaoblené, měkké UI prvky.

## Kdy použít
- Luxusní značky, hotely, bary, gala, kosmetika, prémiová káva a čaj, filmové plakáty.
- Pozvánky, obaly, etikety.

## Kdy nepoužít
- Utilitární aplikace, dashboardy, nízkonákladové značky.

## Ikonické příklady
- Filmové plakáty 20. a 30. let
- Empire State a Chrysler Building
- Obálky Vogue 20. a 30. let

## Assety (`assets/`)
- `assets/sunburst.svg`
- `assets/divider.svg`
- `assets/fan-corner.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://design.tutsplus.com/articles/10-decades-of-design--cms-29370
