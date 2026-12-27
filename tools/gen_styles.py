#!/usr/bin/env python3
"""Generate ~/design/graficke-styly/styles/<NN-slug>/{STYLE.md,tokens.css,assets/*.svg}."""
import os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "styles")
LOOKA = "https://looka.com/blog/graphic-design-styles/"

S = []

S.append(dict(
 slug="01-bauhaus", name="Bauhaus", era="1919–1933", origin="Výmar → Desava → Berlín (Walter Gropius)",
 essence="„Form follows function.“ Spojení umění, řemesla a techniky pro sériovou výrobu. Reakce na ornamentální secesi.",
 looka=["Geometrické tvary","Čisté linie","Omezená paleta, primární barvy pro kontrast","Bezpatkové písmo kvůli čitelnosti","Položil základy moderního designu"],
 fonts=[("display","Jost","900, často jen malá písmena (odkaz na Bayerovo Universal)","Futura, Century Gothic, sans-serif"),("body","Jost","400/500","Futura, sans-serif")],
 palette=[("red","#D7302A","primární akcent, kruh"),("yellow","#F2B71F","trojúhelník, světlý akcent"),("blue","#1E4B9B","čtverec, plochy"),("ink","#111111","linky, text, pruhy"),("paper","#F1ECE1","pozadí (nažloutlý papír)"),("white","#FFFFFF","plocha kompozice")],
 layout=["Asymetrická rovnováha: velké tvary se překrývají, ale celek drží těžiště.","Tlusté černé pruhy (6–14 px) dělí plochu jako konstrukce.","Text často otočený o 90° nebo sázený svisle podél pruhu.","Mřížka je přítomná, ale ne tak přísná jako u švýcarského stylu."],
 motifs=["Kruh = červená, čtverec = modrá, trojúhelník = žlutá (Kandinského přiřazení).","Šipky, šachovnice, plné kruhy, půlkruhy.","Fotomontáž a typofoto (László Moholy-Nagy)."],
 texture="Žádné. Plné, ploché barvy, ostré hrany.",
 motion="Mechanický pohyb: tvary vjíždějí po přímce, rotace o 90°, žádné pružné easingy. GSAP `power2.inOut`, krátké (0,4–0,6 s).",
 do=["Stavět celou kompozici z kruhu, čtverce, trojúhelníku a pruhů.","Držet se 3 primárních barev + černá + papír.","Sázet nadpisy velmi tučně, malými písmeny."],
 dont=["Přechody, stíny, zaoblené rohy u karet.","Patkové nebo dekorativní písmo.","Pastelové nebo sekundární barvy."],
 use=["Kulturní akce, architektura, vzdělávání, výstavy, design produktů.","Značky, které chtějí působit poctivě, konstruktivně a funkčně."],
 avoid=["Luxus a módu, wellness, cokoliv jemného a organického."],
 examples=["Herbert Bayer: písmo Universal (bez verzálek)","Joost Schmidt: plakát výstavy Bauhausu 1923","Marcel Breuer: křeslo Wassily"],
 sources=[LOOKA,"https://inkbotdesign.com/bauhaus-graphic-design/","https://sites.uni.edu/fabos/idc/graphicdesignstyles.htm"],
 radius="0", border="6px solid #111111", shadow="none",
 assets={
 "shapes.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><rect width="400" height="300" fill="#F1ECE1"/><circle cx="120" cy="120" r="90" fill="#D7302A"/><rect x="150" y="120" width="130" height="130" fill="#1E4B9B"/><polygon points="320,30 390,170 250,170" fill="#F2B71F"/><rect x="0" y="262" width="400" height="14" fill="#111"/><rect x="300" y="0" width="12" height="262" fill="#111"/></svg>',
 "pattern-tile.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" fill="#F1ECE1"/><circle cx="30" cy="30" r="24" fill="#D7302A"/><rect x="66" y="6" width="48" height="48" fill="#1E4B9B"/><polygon points="30,66 54,114 6,114" fill="#F2B71F"/><path d="M66 114 A48 48 0 0 1 114 66 V114 Z" fill="#111"/></svg>',
 }))

S.append(dict(
 slug="02-minimalismus", name="Minimalismus", era="kořeny počátek 20. stol., mainstream od 60. let – dnes", origin="Dieter Rams, japonská estetika, švýcarská škola",
 essence="„Dobrý design je co nejméně designu.“ (Dieter Rams) Osekat vše na podstatu, aby sdělení bylo jasné a přímé.",
 looka=["Jednoduchost: jen nezbytné prvky","Čisté linie a negativní prostor","Omezená paleta bez rušivých prvků","Výrazná, přímočará typografie"],
 fonts=[("display","Inter Tight","300 (velké nadpisy lehké), tracking −2 až −3 %","Helvetica Neue, Arial, sans-serif"),("body","Inter Tight","300/400, 15–17 px, řádkování 1,5","system-ui, sans-serif")],
 palette=[("ink","#161616","text, hlavní objekt"),("paper","#F7F6F2","pozadí"),("stone","#EFEDE7","sekundární plocha"),("line","#D4D2CB","vlasové linky 1 px"),("muted","#5E5E59","popisky (kontrast 6:1)"),("accent","#C8553D","jediný akcent, max. 1–2 výskyty")],
 layout=["Negativní prostor ≥ 50 % plochy.","Velkorysé okraje (64 px+ na plakátu, 96 px+ na webu).","Jeden fokální objekt na obrazovku.","Seznamy oddělené vlasovými linkami, ne kartami."],
 motifs=["Jediný geometrický objekt (kruh, tečka, čára).","Produktová fotografie na neutrálním pozadí (MUJI, Apple)."],
 texture="Žádné, nebo jemný papír. Žádné stíny.",
 motion="Pomalé, tiché: fade + posun 8–16 px, 0,6–0,9 s, `power3.out`. Žádné poskakování.",
 do=["Odebírat, dokud nic nejde odebrat.","Jedna akcentní barva, použitá skoupě.","Lehké velké nadpisy proti malému textu."],
 dont=["Víc než 2 řezy písma.","Ikony a dekorace jen pro výplň.","Barevné pozadí sekcí střídané pro „živost“."],
 use=["Prémiové produkty, technologie, architektura, portfolia, fashion (ETQ).","Tam, kde má vyniknout produkt nebo fotografie."],
 avoid=["Dětské a hravé značky, festivaly, cokoliv, co potřebuje energii."],
 examples=["Apple: produkty i reklama","MUJI: přirozená pozadí, minimum textu","ETQ Amsterdam: minimalistická móda"],
 sources=[LOOKA,"https://www.manypixels.co/blog/post/graphic-design-styles"],
 radius="0", border="1px solid #D4D2CB", shadow="none",
 assets={
 "dot-mark.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><rect width="400" height="300" fill="#EFEDE7"/><circle cx="200" cy="150" r="66" fill="#161616"/><circle cx="200" cy="150" r="5" fill="#C8553D"/></svg>',
 "hairline-list.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 160"><rect width="400" height="160" fill="#F7F6F2"/><g stroke="#D4D2CB" stroke-width="1"><line x1="0" y1="20.5" x2="400" y2="20.5"/><line x1="0" y1="60.5" x2="400" y2="60.5"/><line x1="0" y1="100.5" x2="400" y2="100.5"/><line x1="0" y1="140.5" x2="400" y2="140.5"/></g></svg>',
 }))

S.append(dict(
 slug="03-art-deco", name="Art Deco", era="1920–1939 (vrchol 20. léta)", origin="Francie, Paříž (výstava 1925) → celý svět",
 essence="Luxus, glamour a optimismus „bouřlivých dvacátých“. Geometrie strojového věku místo rostlinné secese.",
 looka=["Odvážné geometrické tvary: trojúhelníky, obdélníky, cikcak","Bohaté, hluboké a syté barvy","Luxus: lesk, kovové barvy (zlato, stříbro), okázalé motivy","Symetrie, řád a harmonie"],
 fonts=[("display","Limelight","400, VERZÁLKY, prostrkání 4–8 px","Broadway, Poiret One, serif"),("accent","Poiret One","400, verzálky, prostrkání 6–8 px, štítky","Josefin Sans, sans-serif"),("body","Josefin Sans","300/400","Futura, sans-serif")],
 palette=[("onyx","#0F1414","pozadí"),("gold","#C9A44C","linky, nadpisy, ornament"),("teal","#1F4A47","plocha, pozadí obrazu"),("burgundy","#6E1F2A","druhý akcent"),("ivory","#EFE6CF","text na tmavém")],
 layout=["Přísná středová osa, vše zrcadlově symetrické.","Dvojitý zlatý rám (border + outline s odsazením).","Oddělovač: linka – kosočtverec – linka.","Stupňovité (ziggurat) siluety, vertikální důraz jako mrakodrap."],
 motifs=["Sluneční paprsky z dolního středu.","Vějíře v rozích, oblouky, cikcak, chevrony.","Stylizované mrakodrapy (Chrysler Building), lokomotivy, ženské siluety."],
 texture="Kovový lesk naznačený tenkými zlatými linkami; žádný šum.",
 motion="Slavnostní a souměrné: odhalení ze středu ven (clip-path), paprsky se rozvinou. `power2.out`, 0,8–1,2 s.",
 do=["Zlato na téměř černé nebo petrolejové.","Symetrie a středové zarovnání všeho.","Verzálky s velkým prostrkáním."],
 dont=["Asymetrické layouty.","Pastely nebo neonové barvy.","Zaoblené, měkké UI prvky."],
 use=["Luxusní značky, hotely, bary, gala, kosmetika, prémiová káva a čaj, filmové plakáty.","Pozvánky, obaly, etikety."],
 avoid=["Utilitární aplikace, dashboardy, nízkonákladové značky."],
 examples=["Filmové plakáty 20. a 30. let","Empire State a Chrysler Building","Obálky Vogue 20. a 30. let"],
 sources=[LOOKA,"https://design.tutsplus.com/articles/10-decades-of-design--cms-29370"],
 radius="0 (oblouky jen u motivů)", border="2px solid #C9A44C + outline 1px offset −10px", shadow="none",
 assets={
 "sunburst.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 220"><rect width="400" height="220" fill="#1F4A47"/><g stroke="#C9A44C" stroke-width="2">' + "".join(f'<line x1="200" y1="220" x2="{200+300*__import__("math").cos(__import__("math").radians(a)):.1f}" y2="{220-300*__import__("math").sin(__import__("math").radians(a)):.1f}"/>' for a in range(5,180,8)) + '</g><path d="M110 220 A90 90 0 0 1 290 220 Z" fill="#0F1414" stroke="#C9A44C" stroke-width="3"/><polygon points="185,220 185,120 200,90 215,120 215,220" fill="#C9A44C"/></svg>',
 "divider.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 20"><line x1="0" y1="10" x2="186" y2="10" stroke="#C9A44C" stroke-width="1"/><rect x="193" y="3" width="14" height="14" transform="rotate(45 200 10)" fill="#C9A44C"/><line x1="214" y1="10" x2="400" y2="10" stroke="#C9A44C" stroke-width="1"/></svg>',
 "fan-corner.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><g fill="none" stroke="#C9A44C" stroke-width="2"><path d="M0 120 A120 120 0 0 1 120 0"/><path d="M0 120 A90 90 0 0 1 90 30"/><path d="M0 120 A60 60 0 0 1 60 60"/><line x1="0" y1="120" x2="60" y2="16"/><line x1="0" y1="120" x2="104" y2="60"/></g></svg>',
 }))

S.append(dict(
 slug="04-pop-art", name="Pop Art", era="1950–1970", origin="Británie (50. léta) → USA (Warhol, Lichtenstein)",
 essence="Masová kultura jako vysoké umění. Reklama, komiks a obyčejné zboží s ironií a nadsázkou; umění pro každého.",
 looka=["Křiklavé, kontrastní barvy, které vyvolají emoce","Obrazy masové kultury: TV, reklama, komiks, zboží","Ironie, satira, parodie","Jednoduché, odvážné linie a tvary"],
 fonts=[("display","Bangers","400, verzálky, černý obrys 2–3 px + tvrdý stín 6 px","Impact, Comic Sans MS, sans-serif"),("body","Archivo","500/800","Arial Black, sans-serif")],
 palette=[("yellow","#FFE100","pozadí"),("red","#E8202A","nadpisy, akcent"),("magenta","#FF2E88","plochy"),("cyan","#00AEEF","plochy, Ben-Day tečky"),("ink","#111111","obrysy 4–5 px, stíny"),("white","#FFFFFF","bubliny, karty")],
 layout=["Komiksové panely s tlustým černým rámem.","Warholova mřížka: jeden motiv opakovaný 2×2 nebo 3×3 v různých barvách.","Tvrdé offsetové stíny (5–10 px, bez rozmazání).","Prvky mírně natočené (±3°) pro dynamiku."],
 motifs=["Ben-Day tečky (rastr) jako výplň.","Výbuchy „BUM!“, „POW!“ (hvězdicový polygon).","Řečové bubliny, konzervy, lahve, portréty v neonových barvách."],
 texture="Rastr Ben-Day teček, posunutý soutisk (misregistration).",
 motion="Úderné: scale z 0,6 na 1 s přestřelením (`back.out(2)`), krátké otřesy, nápisy vyskočí.",
 do=["Tlustý černý obrys u všeho.","Základní sytá paleta + černá a bílá.","Humor a nadsázka v textech."],
 dont=["Jemné přechody, tenké linky, tlumené barvy.","Seriózní, korporátní tón."],
 use=["Food & drink, merch, akce pro mladé, hudba, kampaně s humorem, sociální sítě."],
 avoid=["Banky, zdravotnictví, luxus (pokud nejde o ironii)."],
 examples=["Andy Warhol: Campbellovy polévky, Marilyn","Roy Lichtenstein: komiksové obrazy s Ben-Day tečkami","Beatles: Revolver, Sgt. Pepper's"],
 sources=[LOOKA,"https://www.manypixels.co/blog/post/graphic-design-styles"],
 radius="0 (bubliny 22 px)", border="4px solid #111111", shadow="5px 5px 0 #111111",
 assets={
 "burst.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 270"><polygon transform="translate(8 10)" points="150,0 183,81 288,38 222,119 300,167 198,178 216,270 150,205 78,270 96,178 0,167 78,119 12,38 117,81" fill="#111"/><polygon points="150,0 183,81 288,38 222,119 300,167 198,178 216,270 150,205 78,270 96,178 0,167 78,119 12,38 117,81" fill="#FFE100" stroke="#111" stroke-width="4"/><text x="150" y="160" text-anchor="middle" font-family="Bangers, Impact, sans-serif" font-size="70" fill="#E8202A" stroke="#111" stroke-width="2" transform="rotate(-8 150 140)">BUM!</text></svg>',
 "ben-day-tile.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><rect width="16" height="16" fill="#00AEEF"/><circle cx="8" cy="8" r="5" fill="#0078B8"/></svg>',
 "speech-bubble.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 160"><path d="M20 10 H280 Q292 10 292 22 V98 Q292 110 280 110 H110 L60 150 L72 110 H20 Q8 110 8 98 V22 Q8 10 20 10 Z" fill="#fff" stroke="#111" stroke-width="5" stroke-linejoin="round"/></svg>',
 }))

S.append(dict(
 slug="05-swiss", name="Švýcarský styl (International Typographic Style)", era="1950–1970", origin="Švýcarsko: Basilej, Curych (Müller-Brockmann, Armin Hofmann, Max Miedinger)",
 essence="Čistota, čitelnost, objektivita. Univerzální grafický jazyk postavený na mřížce a bezpatkovém písmu.",
 looka=["Přísná mřížka pro text i obraz","Bezpatkové písmo (Helvetica vznikla 1957 ve Švýcarsku)","Objektivní, nepřikrášlená fotografie","Asymetrický, dynamický, ale vyvážený layout"],
 fonts=[("display","Inter","800, tracking −4 až −5 %, malá písmena nebo věty","Helvetica Neue, Helvetica, Arial, sans-serif"),("body","Inter","400/500, 13–15 px, zarovnání vlevo, pravý okraj volný","Helvetica, sans-serif")],
 palette=[("white","#FFFFFF","pozadí"),("ink","#111111","text, plochy"),("red","#E30613","jediný akcent (švýcarská červená)"),("grey","#8C8C8C","sekundární")],
 layout=["Modulární mřížka (6 nebo 12 sloupců, mezera 16–24 px); VŠE sedí na sloupcích.","Zarovnání vlevo, pravý okraj volný (flush-left, ragged-right), nikdy do bloku.","Velké číslice a nadpisy jako grafický prvek.","Asymetrie: těžiště mimo střed, velké bílé plochy."],
 motifs=["Soustředné kruhy a oblouky (Müller-Brockmann, Musica Viva).","Fotografie v ořezu, ne ilustrace.","Silné vodorovné linky jako dělítka."],
 texture="Žádné.",
 motion="Přesné: prvky se posouvají po mřížce, `power2.inOut`, žádné odrazy ani rotace.",
 do=["Nejdřív postavit mřížku, pak sázet.","Jeden grotesk, kontrast velikostí místo řezů.","Hodně bílého místa."],
 dont=["Centrování, zarovnání do bloku.","Dekorace, ornament, ilustrace.","Víc než jedna akcentní barva."],
 use=["Firemní identity, kultura (koncerty, muzea), wayfinding, informační design, editorial, webové aplikace."],
 avoid=["Kde je třeba emoce a hravost na první dobrou (dětské, festivaly)."],
 examples=["Písmo Helvetica (Miedinger & Hoffmann, 1957)","Josef Müller-Brockmann: plakát Beethoven","Plakáty Švýcarské centrály cestovního ruchu"],
 sources=[LOOKA,"https://wikipedia.com/wiki/Swiss_Style_(design)"],
 radius="0", border="4px solid #111111 (dělítka)", shadow="none",
 assets={
 "grid-6col.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000"><g fill="#E30613" fill-opacity="0.08">' + "".join(f'<rect x="{48+i*(704-80)/6+i*16:.1f}" y="0" width="{(704-80)/6:.1f}" height="1000"/>' for i in range(6)) + '</g></svg>',
 "circles.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><rect width="400" height="400" fill="#111"/><circle cx="300" cy="100" r="160" fill="none" stroke="#fff" stroke-width="36"/><circle cx="300" cy="100" r="78" fill="#E30613"/><rect x="0" y="300" width="280" height="12" fill="#fff"/></svg>',
 }))

S.append(dict(
 slug="06-psychedelie", name="Psychedelie", era="konec 60. let (1966–1970)", origin="San Francisco, Haight-Ashbury (Fillmore, Avalon Ballroom)",
 essence="Výraz místo sdělení. Kontrakultura, rocková hudba a rozšířené vědomí; plakát má diváka zastavit a nutit luštit.",
 looka=["Přesycené kontrastní barvy, vizuálně dráždivé","Vířivé vzory a abstraktní tvary napodobující halucinace","Ručně kreslené, zdeformované písmo jako součást obrazu","Surreální, snové motivy a koláže"],
 fonts=[("display","Shrikhand","400, sázet po křivce (SVG textPath), deformovat, vyplnit celý tvar","Cooper Black, serif"),("body","Rubik","400/600","sans-serif")],
 palette=[("orange","#FF5A1F","prstence, nadpisy"),("yellow","#FFD21F","text na fialové"),("pink","#FF3D9A","obrys textu"),("teal","#00C2A8","prstence"),("violet","#6B1FD1","prstence"),("plum","#3A0B6B","pozadí, text na světlém"),("cream","#FFF3D6","tělo textu")],
 layout=["Písmo vyplňuje celý dostupný tvar (kruh, vlnu, siluetu), žádný prázdný prostor.","Soustředné prstence nebo spirály jako pozadí.","Organické zaoblené rámy, žádné rovné hrany.","Čitelnost je záměrně druhořadá (Wes Wilson)."],
 motifs=["Vibrující barvy: dvě různé barvy podobné světlosti vedle sebe (červená/zelená, oranžová/modrá), hrana „bliká“.","Op-art prstence, vlny, kapky, květiny, oči.","Secesní linie (Vídeňská secese byla Wilsonovým vzorem)."],
 texture="Sítotisk, mírný posun barev.",
 motion="Pomalé tekuté vlnění, rotace hue, pulzování prstenců. Smyčky 6–12 s, `sine.inOut`. VŽDY respektovat prefers-reduced-motion (blikání!).",
 do=["Komplementární barvy stejné světlosti pro vibraci.","Text po křivce, deformovaný do tvaru.","Plné vyplnění plochy."],
 dont=["Rovné mřížky, švýcarský pořádek.","Tlumené nebo šedé tóny.","Použít pro důležité informace (ceny, formuláře)."],
 use=["Hudba a festivaly, merch, obaly desek, umělecké akce, retro značky."],
 avoid=["Cokoliv, kde je čitelnost kritická; přístupnost (blikání a kontrast!)."],
 examples=["Yellow Submarine (1968)","Plakáty Victora Moscosa a Wese Wilsona (Fillmore, 56 plakátů 1966–68)","Jimi Hendrix: Axis: Bold as Love"],
 sources=[LOOKA,"https://www.cooperhewitt.org/2020/01/31/remembering-wes-wilson-1937-2020/","https://www.npr.org/2016/05/13/477900499/psychedelic-font-how-wes-wilson-turned-hippie-era-turmoil-into-art"],
 radius="28px / 999px", border="none", shadow="none",
 assets={
 "rings.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><rect width="400" height="400" fill="#6B1FD1"/>' + "".join(f'<circle cx="200" cy="230" r="{r}" fill="{c}"/>' for r,c in zip(range(300,0,-20),["#FF5A1F","#FFD21F","#FF3D9A","#00C2A8","#6B1FD1"]*3)) + '</svg>',
 "wave-text.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 300"><rect width="720" height="300" fill="#3A0B6B"/><path id="w" d="M20 170 C 140 40, 260 300, 380 150 S 600 30, 700 150" fill="none"/><path d="M20 170 C 140 40, 260 300, 380 150 S 600 30, 700 150" fill="none" stroke="#FF5A1F" stroke-width="110" stroke-linecap="round"/><text font-family="Shrikhand, serif" font-size="80" fill="#FFD21F" stroke="#FF3D9A" stroke-width="3" paint-order="stroke"><textPath href="#w" startOffset="50%" text-anchor="middle">Text po vlně</textPath></text></svg>',
 }))

S.append(dict(
 slug="07-postmodernismus", name="Postmodernismus (Memphis, New Wave)", era="1970–1990", origin="Reakce na modernismus; Memphis Group (Milán 1981), Weingart (Basilej)",
 essence="Rozbít pravidla modernismu. Smazat hranici mezi vysokým a nízkým uměním, přijmout složitost, rozpor a rozmanitost.",
 looka=["Eklektická typografie: mix řezů, velikostí, natočení, mimo mřížku","Hravost a ironie, překvapení","Parodie: míchání historických stylů a forem"],
 fonts=[("display-1","Rubik Mono One","400, verzálky","Arial Black, sans-serif"),("display-2","Playfair Display","700 italic (klasická citace)","Bodoni, serif"),("display-3","Space Mono","700, inverzně na černém štítku","Courier New, monospace"),("body","Work Sans","400/600","sans-serif")],
 palette=[("cream","#FFF6E9","pozadí"),("pink","#FF8FB8","plochy, šrafy"),("cyan","#2EC4D6","plochy"),("yellow","#FFD447","plochy, štítky"),("violet","#7B61FF","klikyháky, kurzíva"),("ink","#111111","obrysy 3–4 px, cikcak, text")],
 layout=["Rozbitá mřížka: prvky natočené (±3–12°), překrývající se.","Každé slovo nadpisu jiným písmem a velikostí.","Pastelové plochy s černým obrysem.","Rozházené konfety drobných tvarů po ploše."],
 motifs=["Klikyháky (squiggle), cikcak, terrazzo tečky, šrafované kruhy.","Geometrické tvary jako hračky: kužel, krychle, trojúhelník.","Citace klasiky s nadsázkou."],
 texture="Šrafy (repeating-linear-gradient), terrazzo, laminátové vzory.",
 motion="Hravé: poskakování (`elastic.out`), rotace tvarů, prvky se rozletí a složí (GSAP Flip).",
 do=["Míchat 3 písma v jednom nadpisu.","Pastely + černá linka.","Prvky natočit a nechat překrývat."],
 dont=["Pravidelnou mřížku a symetrii.","Tmavé, luxusní palety.","Brát se vážně."],
 use=["Kreativní studia, akce, móda pro mladé, hračky, kavárny, hudba, kampaně s humorem."],
 avoid=["Konzervativní obory, dlouhé čtení, data."],
 examples=["Memphis Group (Ettore Sottsass, 1981)","Wolfgang Weingart: New Wave / Swiss Punk","Tibor Kalman / M&Co: Remain in Light, časopis Colors"],
 sources=[LOOKA,"https://www.manypixels.co/blog/post/graphic-design-styles"],
 radius="0 nebo 50 % (mix)", border="3–4px solid #111111", shadow="none",
 assets={
 "squiggle.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 80"><path d="M10 50 q 30 -40 60 0 t 60 0 t 60 0 t 60 0 t 60 0" fill="none" stroke="#7B61FF" stroke-width="10" stroke-linecap="round"/></svg>',
 "zigzag.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 60"><polyline points="5,50 35,10 65,50 95,10 125,50 155,10 185,50 215,10 245,50" fill="none" stroke="#111" stroke-width="8"/></svg>',
 "terrazzo-tile.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" fill="#FFF6E9"/><circle cx="20" cy="24" r="5" fill="#111"/><circle cx="88" cy="18" r="4" fill="#FF8FB8"/><rect x="56" y="54" width="12" height="12" fill="#2EC4D6" transform="rotate(30 62 60)"/><polygon points="100,80 112,100 88,100" fill="#FFD447"/><circle cx="30" cy="92" r="6" fill="#7B61FF"/><path d="M60 100 q 6 -8 12 0 t 12 0" fill="none" stroke="#111" stroke-width="3"/></svg>',
 }))

S.append(dict(
 slug="08-brutalismus", name="Brutalismus", era="pol. 20. stol. (architektura) → web od 2014", origin="Architektonický brutalismus (béton brut); Brutalist Websites (2014)",
 essence="Vzdor pravidlům. Syrovost, odhalená kostra, žádná snaha o harmonii; má vyvolat silnou reakci.",
 looka=["Monochromatické nebo ostře kontrastní barvy (černá, bílá, šedá) s výrazným zábleskem barvy","Hrubé, obří, provizorní písmo","Odhalené prvky, „kostra“ designu","Asymetrické, nepředvídatelné rozložení, překrývání"],
 fonts=[("display","Anton","400, VERZÁLKY, 200 px+, může přetékat okraj","Impact, Arial Narrow Bold, sans-serif"),("body","IBM Plex Mono","400/700, 13 px","Courier New, ui-monospace, monospace")],
 palette=[("concrete","#E4E4E0","pozadí"),("ink","#111111","text, rámy 3 px"),("white","#FFFFFF","boxy"),("grey","#8A8A86","sekundární"),("signal","#FF3B00","jediný ostrý akcent"),("acid","#DFFF00","tlačítka"),("link","#0000EE","výchozí modrý odkaz, podtržený")],
 layout=["Viditelné rámečky 3 px kolem každé oblasti (tabulková kostra).","Nadpis tak velký, že přetéká nebo se ořízne.","Výchozí HTML prvky: podtržené modré odkazy, hranatá tlačítka.","Překrývání boxů, tvrdý stín 10 px bez rozmazání."],
 motifs=["Názvy souborů a systémové štítky ([08] SOUBOR.HTML).","Číslování 01_, podtržítka, mono.","Syrové fotky přes text."],
 texture="Žádná nebo hrubé zrno; nic uhlazeného.",
 motion="Bez easingu nebo `steps()`: skoky, blikání kurzoru, okamžité přepnutí. Žádné plynulé animace.",
 do=["Obří písmo, mono pro tělo.","Rámy a dělítka viditelné jako konstrukce.","Jedna křiklavá barva."],
 dont=["Zaoblení, jemné stíny, přechody.","„Hezké“ fotky a ilustrace.","Neopouštět přístupnost: kontrast a fokus musí fungovat."],
 use=["Módní a kreativní značky, galerie, hudba, portfolia, zinové weby, odvážné kampaně."],
 avoid=["Široká veřejnost, e-shopy s nutnou jednoduchostí, starší uživatelé."],
 examples=["Obálky Bloomberg Businessweek (Richard Turley)","Merch Kanye West: The Life of Pablo","Web Balenciaga","Craigslist (raný příklad)"],
 sources=[LOOKA,"https://www.nngroup.com/articles/brutalism-antidesign/","https://webflow.com/blog/brutalism","https://www.smashingmagazine.com/2020/01/split-personality-brutalist-web-development/"],
 radius="0", border="3px solid #111111", shadow="10px 10px 0 #111111",
 assets={
 "grain.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.35 0"/></filter><rect width="300" height="300" filter="url(#n)"/></svg>',
 "raw-arrow.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 60"><path d="M0 30 H170 M150 8 L190 30 L150 52" fill="none" stroke="#111" stroke-width="8" stroke-linejoin="miter"/></svg>',
 }))

S.append(dict(
 slug="09-flat", name="Flat design", era="2010 – dnes (Windows 8 2012, iOS 7 2013)", origin="Smartphony a displeje s vysokým rozlišením; odklon od skeuomorfismu",
 essence="Použitelnost, minimalismus, srozumitelnost. Digitální prostor má vlastní vzhled, nenapodobuje fyzický svět.",
 looka=["Jednoduché prvky, typografie, plné barvy","Funkčnost: každý prvek má účel","Živé, kontrastní barvy","Tučné, čitelné písmo","Mřížky a volný prostor"],
 fonts=[("display","Nunito Sans","900","Segoe UI, Roboto, sans-serif"),("body","Nunito Sans","400/700, 14–16 px","system-ui, sans-serif")],
 palette=[("navy","#2D3047","text, hory"),("coral","#FF6F59","primární akcent"),("green","#43AA8B","úspěch, tráva"),("yellow","#F2C14E","slunce, upozornění"),("blue","#3A86FF","odkazy, dlaždice"),("sky","#8FD3FE","nebe"),("paper","#F7F7F2","pozadí"),("white","#FFFFFF","karty")],
 layout=["Dlaždice v pravidelné mřížce (gap 12–16 px).","Karty bez stínu, odlišené jen barvou plochy, radius 10–20 px.","Ilustrace složené z jednoduchých tvarů (kruh, trojúhelník, obdélník).","Ikony z linek, stejná tloušťka (2–2,5 px), Lucide."],
 motifs=["Ploché krajinky, dlaždice aplikací, piktogramy.","Dlouhý stín (long shadow) jen jako pozdní varianta, střídmě."],
 texture="Žádná. Žádné přechody, stíny, odlesky.",
 motion="Funkční mikrointerakce: 150–250 ms, `power1.out`, změna barvy a mírný scale (0,97) při stisku.",
 do=["Plné barvy, jasné ikony, velké dotykové cíle (≥ 44 px).","Barevný kód podle funkce.","Konzistentní mřížka."],
 dont=["Stíny, přechody, textury, 3D.","Nízký kontrast bílého textu na světlých barvách (žlutá → tmavý text)."],
 use=["Aplikace, UI, infografiky, onboarding, ikonografie, loga, vysvětlující ilustrace."],
 avoid=["Luxus a tradiční řemeslo (působí levně), kde je potřeba hmatovost."],
 examples=["Windows 8: dlaždice Metro","Apple iOS 7","Google Material Design (s náznakem hloubky)"],
 sources=[LOOKA,"https://www.shopify.com/blog/graphic-design-styles"],
 radius="14px (karty), 10px (vzorky)", border="none", shadow="none",
 assets={
 "landscape.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260"><rect width="400" height="260" fill="#8FD3FE"/><circle cx="320" cy="60" r="36" fill="#F2C14E"/><rect x="40" y="50" width="90" height="28" rx="14" fill="#fff"/><circle cx="76" cy="46" r="20" fill="#fff"/><polygon points="-20,220 110,60 240,220" fill="#2D3047"/><polygon points="140,220 250,100 360,220" fill="#4B4F6B"/><rect y="215" width="400" height="45" fill="#43AA8B"/><rect x="336" y="180" width="8" height="38" fill="#6B4F3A"/><circle cx="340" cy="172" r="22" fill="#2E8B6F"/></svg>',
 "icon-tiles.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"><rect x="0" y="0" width="114" height="114" rx="14" fill="#3A86FF"/><rect x="126" y="0" width="114" height="114" rx="14" fill="#FF6F59"/><rect x="0" y="126" width="114" height="114" rx="14" fill="#F2C14E"/><rect x="126" y="126" width="114" height="114" rx="14" fill="#43AA8B"/><g fill="none" stroke-width="5" stroke-linecap="round"><g stroke="#fff"><rect x="35" y="35" width="44" height="40" rx="4"/><path d="M35 47h44"/><path d="M160 40h46v34h-46z"/><path d="M160 42l23 17 23-17"/><path d="M168 205v-36l40-6v34"/><circle cx="161" cy="205" r="8"/><circle cx="201" cy="199" r="8"/></g><g stroke="#2D3047"><circle cx="57" cy="183" r="14"/><path d="M57 155v6M57 205v6M29 183h6M79 183h6"/></g></g></svg>',
 }))

S.append(dict(
 slug="10-soucasny", name="Současný design", era="2020 – dnes", origin="Aktuální trendy, technologie (AI) a kulturní posuny",
 essence="Design „teď a tady“. Velké experimentální písmo, nečekané barvy, mix digitálního a ručního, odpovědnost (udržitelnost, inkluze).",
 looka=["Velká, odvážná, často experimentální typografie","Živé, kontrastní, někdy nekonvenční barevné kombinace","Spojení digitálních a tradičních technik (ruční kresba + vektor)","Udržitelný a společensky odpovědný design"],
 fonts=[("display","Bricolage Grotesque","800, 120–170 px, tracking −5 %, řádkování 0,82","sans-serif"),("hand","Caveat","600, ruční poznámky a šipky","cursive"),("body","Bricolage Grotesque","400/600","sans-serif")],
 palette=[("electric","#2F3BFF","dominantní plocha"),("orange","#FF5B2E","blob, akcent"),("lime","#C6F432","zvýraznění, ruční čáry"),("lilac","#D7C6FF","štítky"),("ink","#141414","text"),("paper","#F2EFE8","pozadí, text na modré")],
 layout=["Obří nadpis přes polovinu plochy, klidně oříznutý.","Velká barevná plocha nahoře, klidná textová část dole.","Ručně kreslené kroužky, šipky a poznámky přes čistou grafiku.","Štítky (pills) s radius 999 px."],
 motifs=["Organické bloby, nálepky, ruční čáry.","Kombinace fotky, 3D, kresby a typografie v jedné kompozici."],
 texture="Volitelně papír nebo zrno pod ručními prvky.",
 motion="Výrazné, ale řízené: SplitText po písmenech, kreslení čar (DrawSVG), scroll-driven odhalení. Respektovat prefers-reduced-motion.",
 do=["Jeden nečekaný barevný pár (elektrická modrá + limetková).","Ruční prvek jako kontrapunkt k přesné typografii.","Obsah s hodnotami (udržitelnost, inkluze) skutečně, ne jako dekorace."],
 dont=["Generický „AI slop“: fialové přechody, glow, emoji ikony.","Kopírovat trend bez důvodu."],
 use=["Startupy, kulturní značky, kampaně, editorial, sociální sítě, eventy, portfolia."],
 avoid=["Obory, kde je nutná nadčasovost a konzervativnost (právo, státní správa)."],
 examples=["Jessica Walsh (&Walsh)","Pentagram: prostorová grafika","Aaron Draplin: tlustá loga a plakáty"],
 sources=[LOOKA,"https://madegooddesigns.com/graphic-design-styles/"],
 radius="12px (vzorky), 999px (štítky), organické bloby", border="none", shadow="none",
 assets={
 "blob.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 220"><path d="M118 8c46 4 92 38 94 88s-34 106-92 114S12 182 8 122 72 4 118 8z" fill="#FF5B2E"/></svg>',
 "hand-circle.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 180"><path d="M60 30 C 140 0, 240 20, 250 90 C 260 155, 140 180, 70 150 C 10 125, 5 50, 80 25" fill="none" stroke="#C6F432" stroke-width="6" stroke-linecap="round"/></svg>',
 "hand-arrow.svg":'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 100"><path d="M60 6 C 50 34, 42 54, 38 86 M 38 86 l -12 -20 M 38 86 l 14 -18" fill="none" stroke="#141414" stroke-width="5" stroke-linecap="round"/></svg>',
 }))


BOARD = {"01-bauhaus": "Main"}
def board_of(slug):
    return BOARD.get(slug, slug)

def gfont_url(fonts, slug=None):
    import re
    src = open(os.path.join(ROOT, "..", "project", board_of(slug) + ".dc.html"), encoding="utf-8").read()
    return re.search(r'https://fonts.googleapis.com/css2[^"]*', src).group(0).replace("&amp;", "&")


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


for s in S:
    d = os.path.join(ROOT, s["slug"])
    fonts = s["fonts"]
    var = lambda role: role.replace("display-", "display").replace(" ", "-")
    css = [f"/* {s['name']} — design tokens. Fonty: @import níže nebo Fontsource (self-host). */",
           f"@import url('{gfont_url(fonts, s['slug'])}');", ":root {"]
    for n, hexv, _ in s["palette"]:
        css.append(f"  --color-{n}: {hexv};")
    for role, fam, _, fb in fonts:
        css.append(f"  --font-{var(role)}: '{fam}', {fb};")
    css += [f"  --radius: {s['radius'].split(' ')[0]};", f"  --border: {s['border'].split(' + ')[0].split(' (')[0]};",
            f"  --shadow: {s['shadow']};", "}"]
    write(os.path.join(d, "tokens.css"), "\n".join(css) + "\n")
    for fn, svg in s["assets"].items():
        write(os.path.join(d, "assets", fn), svg + "\n")

    L = lambda xs: "\n".join(f"- {x}" for x in xs)
    md = f"""# {s['name']}

| | |
|---|---|
| Období | {s['era']} |
| Původ | {s['origin']} |
| Artboard | `../../project/{'Main' if s['slug'].startswith('01') else s['slug']}.dc.html` |
| Tokeny | `tokens.css` |

## Podstata
{s['essence']}

## Charakteristiky podle Looka (zdroj, přesně)
{L(s['looka'])}

## Typografie
| Role | Font (Google Fonts / Fontsource) | Použití | Záloha |
|---|---|---|---|
""" + "\n".join(f"| {r} | {f} | {u} | {fb} |" for r, f, u, fb in fonts) + f"""

Import: `{gfont_url(fonts, s['slug'])}`

## Paleta
| Token | Hex | Role |
|---|---|---|
""" + "\n".join(f"| `--color-{n}` | `{h}` | {r} |" for n, h, r in s["palette"]) + f"""

## Layout a kompozice
{L(s['layout'])}

## Motivy
{L(s['motifs'])}

## Povrch
- Textura: {s['texture']}
- Radius: {s['radius']}
- Rámeček: {s['border']}
- Stín: {s['shadow']}

## Pohyb
{s['motion']}

## Ano
{L(s['do'])}

## Ne
{L(s['dont'])}

## Kdy použít
{L(s['use'])}

## Kdy nepoužít
{L(s['avoid'])}

## Ikonické příklady
{L(s['examples'])}

## Assety (`assets/`)
""" + "\n".join(f"- `assets/{fn}`" for fn in s["assets"]) + f"""

## Zdroje
{L(s['sources'])}
"""
    write(os.path.join(d, "STYLE.md"), md)
    print("ok", s["slug"], len(s["assets"]), "assets")
