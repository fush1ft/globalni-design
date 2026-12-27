# Brutalismus

| | |
|---|---|
| Období | pol. 20. stol. (architektura) → web od 2014 |
| Původ | Architektonický brutalismus (béton brut); Brutalist Websites (2014) |
| Artboard | `../../project/08-brutalismus.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Vzdor pravidlům. Syrovost, odhalená kostra, žádná snaha o harmonii; má vyvolat silnou reakci.

## Charakteristiky podle Looka (zdroj, přesně)
- Monochromatické nebo ostře kontrastní barvy (černá, bílá, šedá) s výrazným zábleskem barvy
- Hrubé, obří, provizorní písmo
- Odhalené prvky, „kostra“ designu
- Asymetrické, nepředvídatelné rozložení, překrývání

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Anton | 400, VERZÁLKY, 200 px+, může přetékat okraj | Impact, Arial Narrow Bold, sans-serif |
| body | IBM Plex Mono | 400/700, 13 px | Courier New, ui-monospace, monospace |

Import: `https://fonts.googleapis.com/css2?family=Anton&family=IBM+Plex+Mono:wght@400;700&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-concrete` | `#E4E4E0` | pozadí |
| `--color-ink` | `#111111` | text, rámy 3 px |
| `--color-white` | `#FFFFFF` | boxy |
| `--color-grey` | `#8A8A86` | sekundární |
| `--color-signal` | `#FF3B00` | jediný ostrý akcent |
| `--color-acid` | `#DFFF00` | tlačítka |
| `--color-link` | `#0000EE` | výchozí modrý odkaz, podtržený |

## Layout a kompozice
- Viditelné rámečky 3 px kolem každé oblasti (tabulková kostra).
- Nadpis tak velký, že přetéká nebo se ořízne.
- Výchozí HTML prvky: podtržené modré odkazy, hranatá tlačítka.
- Překrývání boxů, tvrdý stín 10 px bez rozmazání.

## Motivy
- Názvy souborů a systémové štítky ([08] SOUBOR.HTML).
- Číslování 01_, podtržítka, mono.
- Syrové fotky přes text.

## Povrch
- Textura: Žádná nebo hrubé zrno; nic uhlazeného.
- Radius: 0
- Rámeček: 3px solid #111111
- Stín: 10px 10px 0 #111111

## Pohyb
Bez easingu nebo `steps()`: skoky, blikání kurzoru, okamžité přepnutí. Žádné plynulé animace.

## Ano
- Obří písmo, mono pro tělo.
- Rámy a dělítka viditelné jako konstrukce.
- Jedna křiklavá barva.

## Ne
- Zaoblení, jemné stíny, přechody.
- „Hezké“ fotky a ilustrace.
- Neopouštět přístupnost: kontrast a fokus musí fungovat.

## Kdy použít
- Módní a kreativní značky, galerie, hudba, portfolia, zinové weby, odvážné kampaně.

## Kdy nepoužít
- Široká veřejnost, e-shopy s nutnou jednoduchostí, starší uživatelé.

## Ikonické příklady
- Obálky Bloomberg Businessweek (Richard Turley)
- Merch Kanye West: The Life of Pablo
- Web Balenciaga
- Craigslist (raný příklad)

## Assety (`assets/`)
- `assets/grain.svg`
- `assets/raw-arrow.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://www.nngroup.com/articles/brutalism-antidesign/
- https://webflow.com/blog/brutalism
- https://www.smashingmagazine.com/2020/01/split-personality-brutalist-web-development/
