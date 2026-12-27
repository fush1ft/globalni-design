# globalni-design

Skill pro Claude Code (česky): vyhodnotí projekt, seřadí 10 grafických stylů, nabídne 3–5 nejvhodnějších a pak staví s přesnými tokeny, fonty a SVG motivy vybraného stylu.

Styly: Bauhaus, minimalismus, Art Deco, Pop Art, švýcarský styl, psychedelie, postmodernismus, brutalismus, flat, současný.

## Instalace

```sh
git clone https://github.com/fush1ft/globalni-design ~/.claude/skills/globalni-design
```

Pak v Claude Code napiš `/globalni-design`, nebo prostě zadej designový úkol.

## Obsah

- [SKILL.md](SKILL.md): playbook a banka otázek
- `styles/`: popis, `tokens.css` a SVG assety každého stylu
- `project/`: ukázkové artboardy (formát Claude Design)
- `tools/score.py`: bodovač stylů, `tools/gen_styles.py`: generátor složky `styles/`

Výběr a charakteristiky stylů vycházejí z článku [Looka: Graphic Design Styles](https://looka.com/blog/graphic-design-styles/); další zdroje jsou v jednotlivých `STYLE.md`. Projekt není s Lookou nijak spojený.

## Licence

[MIT](LICENSE)
