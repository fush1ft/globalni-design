---
name: globalni-design
description: Use FIRST for ANY design task, before writing UI, CSS, a page, app screen, deck, poster, logo, social post, Claude Design canvas or picking colors and fonts. Evaluates the project with a playbook, ranks 10 graphic design styles from the Looka guide (Bauhaus, minimalismus, Art Deco, Pop Art, švýcarský styl, psychedelie, postmodernismus, brutalismus, flat, současný), offers the best 3-5 for the user to pick, then builds with that style's exact tokens, fonts and SVG assets. Replaces the old generic Fushift warm-monochrome look. Triggers: design, UI, web, landing page, styl, vzhled, barvy, font, plakát, prezentace, redesign, "aby to vypadalo".
---

# Globální design: 10 grafických stylů

Knihovna 10 stylů podle článku Looka *Graphic Design Styles: A Visual Guide From Modern to Contemporary*
(https://looka.com/blog/graphic-design-styles/), doplněná o další zdroje (Cooper Hewitt, NN/g, Webflow…).
Z 11 stylů článku je vynechaný „Modernismus“ (zastřešuje Bauhaus, švýcarský styl a minimalismus).

**Výchozí generický Fushift styl (teplá monochromní editorial, Instrument Serif) se už NEPOUŽÍVÁ**, pokud o něj uživatel výslovně nepožádá.

## Soubory (vše relativně k tomuto SKILL.md)

| Cesta | Co to je |
|---|---|
| `styles/<NN-slug>/STYLE.md` | přesný popis stylu: Looka charakteristiky, fonty, paleta s hexy, layout, motivy, pohyb, ano/ne, kdy použít |
| `styles/<NN-slug>/tokens.css` | CSS proměnné (`--color-*`, `--font-*`, `--radius`, `--border`, `--shadow`) + import fontů |
| `styles/<NN-slug>/assets/*.svg` | hotové motivy (tvary, vzory, výbuchy, vlny, ikony…) k přímému použití |
| `project/*.dc.html` | ukázkové artboardy 800×1000 |
| `tools/score.py` | bodovač: seřadí styly pro brief (8 os) a penalizuje nedávno použité |
| `tools/gen_styles.py` | zdroj dat; po úpravě spusť a přegeneruje STYLE.md, tokens.css a assety |
| `usage-log.md` | lokální log voleb (kvůli střídání stylů, není v gitu; když chybí, založ ho s řádky `\| datum \| slug \| projekt \|`) |

Slugy: `01-bauhaus` `02-minimalismus` `03-art-deco` `04-pop-art` `05-swiss` `06-psychedelie` `07-postmodernismus` `08-brutalismus` `09-flat` `10-soucasny`.

## Playbook: výběr stylu pro projekt

Postup se spouští u každé nové designové práce. Když uživatel styl už jmenoval („udělej to v Art Deco“), přeskoč na krok 5.

1. **Přečti projekt.** README, CLAUDE.md, existující CSS a branding, obsah, cílovou skupinu a účel. Má projekt vlastní značku (logo, barvy)? Pak styl jen ladí kompozici a motivy, barvy značky mají přednost.
2. **Polož si otázky.** Z banky níže si vyber **6–8 otázek, které jsou pro tenhle projekt nejvýmluvnější**, a pokaždé jinou kombinaci (ne vždy stejných prvních 8). Odpověz si z toho, co jsi zjistil. Na co odpověď nevíš a je zásadní, se zeptej uživatele (spolu s výběrem stylu v kroku 4, žádné samostatné kolo otázek).
3. **Ohodnoť osy 1–5 a spusť bodovač:**
   `python3 tools/score.py E F L H R C A X --top 5`
   | Osa | 1 | 5 |
   |---|---|---|
   | E energie | klidné | hlučné |
   | F formálnost | uvolněné | formální |
   | L luxus | dostupné | prémiové |
   | H hravost | vážné | vtipné |
   | R retro | dnešek | silná historická vazba |
   | C čitelnost a funkce | výraz je víc | data, formuláře, přístupnost kritické |
   | A publikum | starší | mladé |
   | X odvaha | bezpečné | experimentální |
   Bodovač penalizuje styly z posledních 3 záznamů v `usage-log.md`, aby se výběr točil.
4. **Předlož 3–5 nejlepších** přes `AskUserQuestion` (max 4 možnosti: top 3 + 4. jako „divoká karta“ z míst 4–6 nebo hybrid, např. „švýcarská mřížka + pop-art akcenty“). U každé jedna věta *proč sedí právě tomuhle projektu*. Pátý kandidát může být zmíněný v textu otázky. Doporučený první s „(Recommended)“.
5. **Načti zvolený styl:** `styles/<slug>/STYLE.md` celý, `tokens.css`, projdi `assets/`. Volitelně se podívej na artboard v `project/`.
6. **Stav podle stylu.** Tokeny zkopíruj do projektu (fonty přes Fontsource self-host, pokud projekt bundluje; jinak import z tokens.css), SVG assety zkopíruj do projektu a uprav. Knihovny podle `LIBRARIES.md`/CLAUDE.md (GSAP, Motion, Lenis, Open Props/Tailwind v4, shadcn/Radix vždy přebarvené do stylu, Lucide). Pohyb podle sekce „Pohyb“ v STYLE.md, vždy s `prefers-reduced-motion`. Tmavý režim: odvoď z palety stylu (Art Deco a psychedelie jsou tmavé už v základu; minimalismus a švýcarský styl invertuj ink/paper).
7. **Zkontroluj proti „Ano/Ne“** v STYLE.md a přidej řádek do `usage-log.md`.

## Banka otázek (vyber 6–8, střídej)

1. Kdo je publikum a kolik mu je?
2. Má produkt působit jako luxus, nebo dostupně?
3. Jaký jeden pocit má člověk mít po 3 sekundách?
4. Je hlavní obsah text, data, obraz, nebo produkt?
5. Jak kritická je čitelnost (formuláře, ceny, přístupnost, starší lidé)?
6. Váže se značka k nějakému období, místu nebo hudbě?
7. Kde to poběží: mobil, plakát, projekce, tisk, TV?
8. Je tón vážný, ironický, nebo hravý?
9. Kdo jsou konkurenti a jak vypadají? (chceme se odlišit, nebo zapadnout?)
10. Kolik obsahu je na jedné obrazovce: hodně, nebo jedno sdělení?
11. Má to být nadčasové (roky), nebo kampaň (týdny)?
12. Existuje logo nebo barvy, které musí zůstat?
13. Jak odvážný je zadavatel / uživatel ochotný být?
14. Je to kulturní, komerční, nebo technický projekt?
15. Pracuje design s fotografiemi, ilustracemi, nebo jen typografií?
16. Je potřeba silný pohyb a animace, nebo klid?
17. Je cílem prodat, informovat, nebo zaujmout a pobavit?
18. Jak dlouho se na to člověk bude dívat: vteřinu (plakát), nebo hodiny (aplikace)?

## Rychlý přehled stylů

| Slug | Jádro | Typicky pro |
|---|---|---|
| 01-bauhaus | kruh/čtverec/trojúhelník, primární barvy, malá písmena | kultura, vzdělávání, architektura |
| 02-minimalismus | negativní prostor, 1 akcent, lehký grotesk | prémiové produkty, portfolia, tech |
| 03-art-deco | zlato na černé, symetrie, paprsky, verzálky | luxus, hotely, bary, pozvánky |
| 04-pop-art | Ben-Day tečky, tlusté obrysy, komiks, ironie | food, merch, mládež, kampaně |
| 05-swiss | mřížka, Helvetica/Inter, flush-left, červená | identity, informační design, aplikace |
| 06-psychedelie | vibrující barvy, text po křivce, víry | hudba, festivaly, merch |
| 07-postmodernismus | Memphis: klikyháky, mix písem, pastely + černá | kreativní studia, akce, hračky |
| 08-brutalismus | obří Anton, mono, rámy 3 px, výchozí odkazy | móda, galerie, portfolia, ziny |
| 09-flat | plné barvy, dlaždice, line ikony, žádné stíny | aplikace, UI, infografiky |
| 10-soucasny | obří písmo, elektrická modrá + limetka, ruční čáry | startupy, kampaně, editorial |

## Údržba

- Úprava stylu: změň data v `tools/gen_styles.py`, pak `python3 tools/gen_styles.py`. Ručně upravené STYLE.md by se přepsaly.
- Bodovač: `python3 tools/score.py --selfcheck`.
- Nový styl: přidej záznam do `gen_styles.py` i profil do `PROFILES` v `score.py`.
