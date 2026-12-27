# Psychedelie

| | |
|---|---|
| Období | konec 60. let (1966–1970) |
| Původ | San Francisco, Haight-Ashbury (Fillmore, Avalon Ballroom) |
| Artboard | `../../project/06-psychedelie.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Výraz místo sdělení. Kontrakultura, rocková hudba a rozšířené vědomí; plakát má diváka zastavit a nutit luštit.

## Charakteristiky podle Looka (zdroj, přesně)
- Přesycené kontrastní barvy, vizuálně dráždivé
- Vířivé vzory a abstraktní tvary napodobující halucinace
- Ručně kreslené, zdeformované písmo jako součást obrazu
- Surreální, snové motivy a koláže

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Shrikhand | 400, sázet po křivce (SVG textPath), deformovat, vyplnit celý tvar | Cooper Black, serif |
| body | Rubik | 400/600 | sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Shrikhand&family=Rubik:wght@400;600&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-orange` | `#FF5A1F` | prstence, nadpisy |
| `--color-yellow` | `#FFD21F` | text na fialové |
| `--color-pink` | `#FF3D9A` | obrys textu |
| `--color-teal` | `#00C2A8` | prstence |
| `--color-violet` | `#6B1FD1` | prstence |
| `--color-plum` | `#3A0B6B` | pozadí, text na světlém |
| `--color-cream` | `#FFF3D6` | tělo textu |

## Layout a kompozice
- Písmo vyplňuje celý dostupný tvar (kruh, vlnu, siluetu), žádný prázdný prostor.
- Soustředné prstence nebo spirály jako pozadí.
- Organické zaoblené rámy, žádné rovné hrany.
- Čitelnost je záměrně druhořadá (Wes Wilson).

## Motivy
- Vibrující barvy: dvě různé barvy podobné světlosti vedle sebe (červená/zelená, oranžová/modrá), hrana „bliká“.
- Op-art prstence, vlny, kapky, květiny, oči.
- Secesní linie (Vídeňská secese byla Wilsonovým vzorem).

## Povrch
- Textura: Sítotisk, mírný posun barev.
- Radius: 28px / 999px
- Rámeček: none
- Stín: none

## Pohyb
Pomalé tekuté vlnění, rotace hue, pulzování prstenců. Smyčky 6–12 s, `sine.inOut`. VŽDY respektovat prefers-reduced-motion (blikání!).

## Ano
- Komplementární barvy stejné světlosti pro vibraci.
- Text po křivce, deformovaný do tvaru.
- Plné vyplnění plochy.

## Ne
- Rovné mřížky, švýcarský pořádek.
- Tlumené nebo šedé tóny.
- Použít pro důležité informace (ceny, formuláře).

## Kdy použít
- Hudba a festivaly, merch, obaly desek, umělecké akce, retro značky.

## Kdy nepoužít
- Cokoliv, kde je čitelnost kritická; přístupnost (blikání a kontrast!).

## Ikonické příklady
- Yellow Submarine (1968)
- Plakáty Victora Moscosa a Wese Wilsona (Fillmore, 56 plakátů 1966–68)
- Jimi Hendrix: Axis: Bold as Love

## Assety (`assets/`)
- `assets/rings.svg`
- `assets/wave-text.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://www.cooperhewitt.org/2020/01/31/remembering-wes-wilson-1937-2020/
- https://www.npr.org/2016/05/13/477900499/psychedelic-font-how-wes-wilson-turned-hippie-era-turmoil-into-art
