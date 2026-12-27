# Současný design

| | |
|---|---|
| Období | 2020 – dnes |
| Původ | Aktuální trendy, technologie (AI) a kulturní posuny |
| Artboard | `../../project/10-soucasny.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Design „teď a tady“. Velké experimentální písmo, nečekané barvy, mix digitálního a ručního, odpovědnost (udržitelnost, inkluze).

## Charakteristiky podle Looka (zdroj, přesně)
- Velká, odvážná, často experimentální typografie
- Živé, kontrastní, někdy nekonvenční barevné kombinace
- Spojení digitálních a tradičních technik (ruční kresba + vektor)
- Udržitelný a společensky odpovědný design

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Bricolage Grotesque | 800, 120–170 px, tracking −5 %, řádkování 0,82 | sans-serif |
| hand | Caveat | 600, ruční poznámky a šipky | cursive |
| body | Bricolage Grotesque | 400/600 | sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,800&family=Caveat:wght@600&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-electric` | `#2F3BFF` | dominantní plocha |
| `--color-orange` | `#FF5B2E` | blob, akcent |
| `--color-lime` | `#C6F432` | zvýraznění, ruční čáry |
| `--color-lilac` | `#D7C6FF` | štítky |
| `--color-ink` | `#141414` | text |
| `--color-paper` | `#F2EFE8` | pozadí, text na modré |

## Layout a kompozice
- Obří nadpis přes polovinu plochy, klidně oříznutý.
- Velká barevná plocha nahoře, klidná textová část dole.
- Ručně kreslené kroužky, šipky a poznámky přes čistou grafiku.
- Štítky (pills) s radius 999 px.

## Motivy
- Organické bloby, nálepky, ruční čáry.
- Kombinace fotky, 3D, kresby a typografie v jedné kompozici.

## Povrch
- Textura: Volitelně papír nebo zrno pod ručními prvky.
- Radius: 12px (vzorky), 999px (štítky), organické bloby
- Rámeček: none
- Stín: none

## Pohyb
Výrazné, ale řízené: SplitText po písmenech, kreslení čar (DrawSVG), scroll-driven odhalení. Respektovat prefers-reduced-motion.

## Ano
- Jeden nečekaný barevný pár (elektrická modrá + limetková).
- Ruční prvek jako kontrapunkt k přesné typografii.
- Obsah s hodnotami (udržitelnost, inkluze) skutečně, ne jako dekorace.

## Ne
- Generický „AI slop“: fialové přechody, glow, emoji ikony.
- Kopírovat trend bez důvodu.

## Kdy použít
- Startupy, kulturní značky, kampaně, editorial, sociální sítě, eventy, portfolia.

## Kdy nepoužít
- Obory, kde je nutná nadčasovost a konzervativnost (právo, státní správa).

## Ikonické příklady
- Jessica Walsh (&Walsh)
- Pentagram: prostorová grafika
- Aaron Draplin: tlustá loga a plakáty

## Assety (`assets/`)
- `assets/blob.svg`
- `assets/hand-circle.svg`
- `assets/hand-arrow.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://madegooddesigns.com/graphic-design-styles/
