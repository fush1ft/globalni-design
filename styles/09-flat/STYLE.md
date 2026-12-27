# Flat design

| | |
|---|---|
| Období | 2010 – dnes (Windows 8 2012, iOS 7 2013) |
| Původ | Smartphony a displeje s vysokým rozlišením; odklon od skeuomorfismu |
| Artboard | `../../project/09-flat.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
Použitelnost, minimalismus, srozumitelnost. Digitální prostor má vlastní vzhled, nenapodobuje fyzický svět.

## Charakteristiky podle Looka (zdroj, přesně)
- Jednoduché prvky, typografie, plné barvy
- Funkčnost: každý prvek má účel
- Živé, kontrastní barvy
- Tučné, čitelné písmo
- Mřížky a volný prostor

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
| display | Nunito Sans | 900 | Segoe UI, Roboto, sans-serif |
| body | Nunito Sans | 400/700, 14–16 px | system-ui, sans-serif |

Import: `https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,400;6..12,700;6..12,900&display=swap`

## Paleta
| Token | Hex | Role |
|---|---|---|
| `--color-navy` | `#2D3047` | text, hory |
| `--color-coral` | `#FF6F59` | primární akcent |
| `--color-green` | `#43AA8B` | úspěch, tráva |
| `--color-yellow` | `#F2C14E` | slunce, upozornění |
| `--color-blue` | `#3A86FF` | odkazy, dlaždice |
| `--color-sky` | `#8FD3FE` | nebe |
| `--color-paper` | `#F7F7F2` | pozadí |
| `--color-white` | `#FFFFFF` | karty |

## Layout a kompozice
- Dlaždice v pravidelné mřížce (gap 12–16 px).
- Karty bez stínu, odlišené jen barvou plochy, radius 10–20 px.
- Ilustrace složené z jednoduchých tvarů (kruh, trojúhelník, obdélník).
- Ikony z linek, stejná tloušťka (2–2,5 px), Lucide.

## Motivy
- Ploché krajinky, dlaždice aplikací, piktogramy.
- Dlouhý stín (long shadow) jen jako pozdní varianta, střídmě.

## Povrch
- Textura: Žádná. Žádné přechody, stíny, odlesky.
- Radius: 14px (karty), 10px (vzorky)
- Rámeček: none
- Stín: none

## Pohyb
Funkční mikrointerakce: 150–250 ms, `power1.out`, změna barvy a mírný scale (0,97) při stisku.

## Ano
- Plné barvy, jasné ikony, velké dotykové cíle (≥ 44 px).
- Barevný kód podle funkce.
- Konzistentní mřížka.

## Ne
- Stíny, přechody, textury, 3D.
- Nízký kontrast bílého textu na světlých barvách (žlutá → tmavý text).

## Kdy použít
- Aplikace, UI, infografiky, onboarding, ikonografie, loga, vysvětlující ilustrace.

## Kdy nepoužít
- Luxus a tradiční řemeslo (působí levně), kde je potřeba hmatovost.

## Ikonické příklady
- Windows 8: dlaždice Metro
- Apple iOS 7
- Google Material Design (s náznakem hloubky)

## Assety (`assets/`)
- `assets/landscape.svg`
- `assets/icon-tiles.svg`

## Zdroje
- https://looka.com/blog/graphic-design-styles/
- https://www.shopify.com/blog/graphic-design-styles
