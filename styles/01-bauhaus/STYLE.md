# Bauhaus

| | |
|---|---|
| Období | 1919–1933 |
| Původ | Výmar → Desava → Berlín (Walter Gropius) |
| Artboard | `../../project/Main.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
„Form follows function.“ Spojení umění, řemesla a techniky pro sériovou výrobu. Reakce na ornamentální secesi.

## Charakteristiky podle Looka (zdroj, přesně)
- Geometrické tvary
- Čisté linie
- Omezená paleta, primární barvy pro kontrast
- Bezpatkové písmo kvůli čitelnosti
- Položil základy moderního designu

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Jost | 900, často jen malá písmena (odkaz na Bayerovo Universal) | Futura, Century Gothic, sans-serif |
| body | Jost | 400/500 | Futura, sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Jost:wght@400;500;700;900&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-red` | `#D7302A` | primární akcent, kruh |
| `--color-yellow` | `#F2B71F` | trojúhelník, světlý akcent |
| `--color-blue` | `#1E4B9B` | čtverec, plochy |
| `--color-ink` | `#111111` | linky, text, pruhy |
| `--color-paper` | `#F1ECE1` | pozadí (nažloutlý papír) |
| `--color-white` | `#FFFFFF` | plocha kompozice |

## Layout a kompozice
- Asymetrická rovnováha: velké tvary se překrývají, ale celek drží těžiště.
- Tlusté černé pruhy (6–14 px) dělí plochu jako konstrukce.
- Text často otočený o 90° nebo sázený svisle podél pruhu.
- Mřížka je přítomná, ale ne tak přísná jako u švýcarského stylu.

## Motivy
- Kruh = červená, čtverec = modrá, trojúhelník = žlutá (Kandinského přiřazení).
- Šipky, šachovnice, plné kruhy, půlkruhy.
- Fotomontáž a typofoto (László Moholy-Nagy).

## Povrch
- Textura: Žádné. Plné, ploché barvy, ostré hrany.
- Radius: 0
- Rámeček: 6px solid #111111
- Stín: none

## Pohyb
Mechanický pohyb: tvary vjíždějí po přímce, rotace o 90°, žádné pružné easingy. GSAP `power2.inOut`, krátké (0,4–0,6 s).

## Ano
- Stavět celou kompozici z kruhu, čtverce, trojúhelníku a pruhů.
- Držet se 3 primárních barev + černá + papír.
- Sázet nadpisy velmi tučně, malými písmeny.

## Ne
- Přechody, stíny, zaoblené rohy u karet.
- Patkové nebo dekorativní písmo.
- Pastelové nebo sekundární barvy.

## Kdy použít
- Kulturní akce, architektura, vzdělávání, výstavy, design produktů.
- Značky, které chtějí působit poctivě, konstruktivně a funkčně.

## Kdy nepoužít
- Luxus a módu, wellness, cokoliv jemného a organického.

## Ikonické příklady
- Herbert Bayer: písmo Universal (bez verzálek)
- Joost Schmidt: plakát výstavy Bauhausu 1923
- Marcel Breuer: křeslo Wassily

## Assety (`assets/`)
- `assets/shapes.svg`
- `assets/pattern-tile.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://inkbotdesign.com/bauhaus-graphic-design/
- https://sites.uni.edu/fabos/idc/graphicdesignstyles.htm
