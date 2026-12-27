# Minimalismus

| | |
|---|---|
| Období | kořeny počátek 20. stol., mainstream od 60. let – dnes |
| Původ | Dieter Rams, japonská estetika, švýcarská škola |
| Artboard | `../../project/02-minimalismus.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
„Dobrý design je co nejméně designu.“ (Dieter Rams) Osekat vše na podstatu, aby sdělení bylo jasné a přímé.

## Charakteristiky podle Looka (zdroj, přesně)
- Jednoduchost: jen nezbytné prvky
- Čisté linie a negativní prostor
- Omezená paleta bez rušivých prvků
- Výrazná, přímočará typografie

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Inter Tight | 300 (velké nadpisy lehké), tracking −2 až −3 % | Helvetica Neue, Arial, sans-serif |
| body | Inter Tight | 300/400, 15–17 px, řádkování 1,5 | system-ui, sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-ink` | `#161616` | text, hlavní objekt |
| `--color-paper` | `#F7F6F2` | pozadí |
| `--color-stone` | `#EFEDE7` | sekundární plocha |
| `--color-line` | `#D4D2CB` | vlasové linky 1 px |
| `--color-muted` | `#5E5E59` | popisky (kontrast 6:1) |
| `--color-accent` | `#C8553D` | jediný akcent, max. 1–2 výskyty |

## Layout a kompozice
- Negativní prostor ≥ 50 % plochy.
- Velkorysé okraje (64 px+ na plakátu, 96 px+ na webu).
- Jeden fokální objekt na obrazovku.
- Seznamy oddělené vlasovými linkami, ne kartami.

## Motivy
- Jediný geometrický objekt (kruh, tečka, čára).
- Produktová fotografie na neutrálním pozadí (MUJI, Apple).

## Povrch
- Textura: Žádné, nebo jemný papír. Žádné stíny.
- Radius: 0
- Rámeček: 1px solid #D4D2CB
- Stín: none

## Pohyb
Pomalé, tiché: fade + posun 8–16 px, 0,6–0,9 s, `power3.out`. Žádné poskakování.

## Ano
- Odebírat, dokud nic nejde odebrat.
- Jedna akcentní barva, použitá skoupě.
- Lehké velké nadpisy proti malému textu.

## Ne
- Víc než 2 řezy písma.
- Ikony a dekorace jen pro výplň.
- Barevné pozadí sekcí střídané pro „živost“.

## Kdy použít
- Prémiové produkty, technologie, architektura, portfolia, fashion (ETQ).
- Tam, kde má vyniknout produkt nebo fotografie.

## Kdy nepoužít
- Dětské a hravé značky, festivaly, cokoliv, co potřebuje energii.

## Ikonické příklady
- Apple: produkty i reklama
- MUJI: přirozená pozadí, minimum textu
- ETQ Amsterdam: minimalistická móda

## Assety (`assets/`)
- `assets/dot-mark.svg`
- `assets/hairline-list.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://www.manypixels.co/blog/post/graphic-design-styles
