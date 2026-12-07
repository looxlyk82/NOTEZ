/* Grinchmas Craft Studio — data */
const SECTIONS = [
  {
    id: "templates", num: "01", cat: "templates",
    title: 'Cut &amp; <em>sew.</em>',
    desc: "Felt molds, applique patterns and paper craft sheets. Every piece is labeled with its colour and how many times to cut it — print at 100%, pin to felt, cut, assemble.",
    kicker: "FELT · APPLIQUE · PAPER CRAFT",
  },
  {
    id: "tags", num: "02", cat: "tags",
    title: 'Tag <em>everything.</em>',
    desc: "Sheets of ready-made gift tags. Print on card stock, cut along the frames, punch the holes and tie. A to:/from: line on every tag, sarcasm included at no extra charge.",
    kicker: "GIFT TAGS · LABELS",
  },
  {
    id: "coloring", num: "03", cat: "coloring",
    title: 'Color it <em>in.</em>',
    desc: "Line-art sheets and drawing grids sized for little hands and impatient grown-ups. Pencils, crayons or felt tips — staying inside the lines is optional.",
    kicker: "COLORING PAGES · LINE ART",
  },
  {
    id: "decals", num: "04", cat: "decals",
    title: 'Tiny <em>canvases.</em>',
    desc: "Nail-sized oval decals: print on waterslide paper or sticker sheet, cut out the ovals, and wear the whole Whoville chorus on ten fingertips.",
    kicker: "NAIL DECALS · OVALS",
  },
  {
    id: "posters", num: "05", cat: "posters",
    title: 'Pin it <em>up.</em>',
    desc: "Vintage-style infographic posters in the same storybook palette — for the fridge, the classroom door or the cave wall above the fireplace.",
    kicker: "POSTERS · INFOGRAPHICS",
  },
];

const ITEMS = [
  /* ----- originals (your uploads) ----- */
  {
    dir: "uploads", file: "grinch-felt-template-molde-pt.jpg",
    title: "Molde de Feltro — Grinch Baby",
    cat: "templates", origin: "original", lang: "PT",
    desc: "Portuguese felt cut-out sheet: hat, head, eyes, brows, body, arms, mittens and boots — each piece with its colour and quantity.",
  },
  {
    dir: "uploads", file: "grinch-aplique-patron-es.jpg",
    title: "Patrón de Aplique — Grinchina Navideña",
    cat: "templates", origin: "original", lang: "ES",
    desc: "Spanish applique pattern with the assembled reference on the left and every cut piece — face, hat, dress, arms, legs — labeled on the right.",
  },
  {
    dir: "uploads", file: "grinch-funny-gift-tags.jpg",
    title: "Funny Gift Tags",
    cat: "tags", origin: "original", lang: "EN",
    desc: "Nine watercolor tags with the mean one's finest one-liners, from “Stay out of my way” to “Current mood”.",
  },
  {
    dir: "uploads", file: "grinch-vintage-gift-tags.jpg",
    title: "Vintage Gift Tags",
    cat: "tags", origin: "original", lang: "EN",
    desc: "Twelve retro tags in mid-century cream, red and green — scalloped borders, snowy Whoville scenes and classic Grinchmas wishes.",
  },
  {
    dir: "generated", file: "tags-funny-v2.jpg",
    title: "Funny Gift Tags — Set 2",
    cat: "tags", origin: "new", lang: "EN",
    desc: "Nine new watercolor tags with a chubbier, cheerier green fellow — cozy puns, fairy lights and one very smug pair of sunglasses.",
  },
  {
    dir: "generated", file: "tags-vintage-v2.jpg",
    title: "Vintage Gift Tags — Set 2",
    cat: "tags", origin: "new", lang: "EN",
    desc: "Twelve more retro tags: scalloped borders, snowy villages, a sleigh over the rooftops and classic mid-century wishes.",
  },
  {
    dir: "generated", file: "tags-place-cards.png",
    title: "Who-feast Place Cards",
    cat: "tags", origin: "new", lang: "EN",
    desc: "Eight tent cards for the Christmas table: pudding, cocoa, mistletoe — and one dog wearing his best antler.",
  },
  {
    dir: "generated", file: "tags-advent.png",
    title: "Christmas Countdown",
    cat: "tags", origin: "new", lang: "EN",
    desc: "A watercolor advent sheet: twenty-four numbered tags from 1 to 24 — one to snip open every December morning.",
  },
  {
    dir: "uploads", file: "grinch-drawing-grids.jpg",
    title: "Drawing Grid Worksheets",
    cat: "coloring", origin: "original", lang: "EN",
    desc: "Grid-guided drawing practice: copy each character square by square — faces, hands and a gingerbread friend included.",
  },
  {
    dir: "uploads", file: "grinch-minimal-lineart.jpg",
    title: "Minimal Line Art Set",
    cat: "coloring", origin: "original", lang: "EN",
    desc: "Six single-weight outlines — the Santa-hat face, the ornament hand, the sly profile — perfect for tracing or papercutting.",
  },
  {
    dir: "uploads", file: "grinch-lineart-character-set.jpg",
    title: "Line Art Character Set",
    cat: "coloring", origin: "original", lang: "EN",
    desc: "A big printable set of the whole cast in clean black line art, ready to color, cut or shrink into stickers.",
  },
  {
    dir: "uploads", file: "grinch-nail-decals-mixed.jpg",
    title: "Nail Decals — Mixed Sheet",
    cat: "decals", origin: "original", lang: "EN",
    desc: "Oval nail decals in two finishes: outline sketches on top, fully colored miniatures below, plus a matching seamless pattern.",
  },
  {
    dir: "uploads", file: "grinch-nail-decals-collage.jpg",
    title: "Nail Decals — Line & Color",
    cat: "decals", origin: "original", lang: "EN",
    desc: "Nail-sized ovals of faces, hands and Max — with a bonus Grinch-pattern sheet for wrapping paper or phone cases.",
  },
  {
    dir: "generated", file: "nail-decals-v2.png",
    title: "Nail Decals — Merry Grinchmas",
    cat: "decals", origin: "new", lang: "EN",
    desc: "A fresh decal grid: sketch rows on top, full-colour rows below — faces, Max, Cindy, baubles, snowflakes and the GRINCHMAS script.",
  },
  {
    dir: "uploads", file: "grinch-personality-infographic.jpg",
    title: "Personality Analysis",
    cat: "posters", origin: "original", lang: "EN",
    desc: "A fictional character study in eight panels: traits, drives, defenses, strengths, the arc from isolation to generosity — and the big takeaway.",
  },

  /* ----- new designs ----- */
  {
    dir: "generated", file: "molde-feltro-max.png",
    title: "Molde de Feltro — Max, o Cachorro",
    cat: "templates", origin: "new", lang: "PT",
    desc: "New sheet in the same style: every piece of the one-antlered dog — body, ears, snout, collar, bell and the little hat — labeled in Portuguese.",
  },
  {
    dir: "generated", file: "patron-aplique-cindy.png",
    title: "Patrón de Aplique — Cindy Navideña",
    cat: "templates", origin: "new", lang: "ES",
    desc: "A Spanish applique pattern for the littlest Who: bow, dress, arms, legs and shoes, all sixteen pieces labeled beside the dashed divider.",
  },
  {
    dir: "generated", file: "molde-bandeirinhas.png",
    title: "Molde de Bandeirinhas — Merry Grinchmas",
    cat: "templates", origin: "new", lang: "PT",
    desc: "A bunting banner mold: letters and motifs on dotted-line pennants with marked holes for the string. Print, cut, hang.",
  },
  {
    dir: "generated", file: "mascaras-festa.png",
    title: "Máscaras de Festa — Edição Natalina",
    cat: "templates", origin: "new", lang: "PT",
    desc: "Two party masks to cut, color and tie on: the green fellow himself and the dog with the single antler.",
  },
  {
    dir: "generated", file: "molde-feltro-arvore.png",
    title: "Molde de Feltro — Árvore de Natal",
    cat: "templates", origin: "new", lang: "PT",
    desc: "A tree of your own: three layers, trunk, star, baubles and garland — every piece labeled with colour and quantity.",
  },
  {
    dir: "generated", file: "patron-aplique-perrito.png",
    title: "Patrón de Aplique — Perrito Navideño",
    cat: "templates", origin: "new", lang: "ES",
    desc: "The one-antlered puppy gets his own pattern: thirteen labeled pieces from cuerno to campana, reference assembled on the left.",
  },
  {
    dir: "generated", file: "cartao-dobravel.png",
    title: "Cartão Dobrável — Merry Grinchmas",
    cat: "templates", origin: "new", lang: "PT",
    desc: "A fold-in-the-middle card: colour the cover, sign the message inside, glue the tab and gift it.",
  },
  {
    dir: "generated", file: "coloring-ovals-v2.png",
    title: "Coloring Ovals — Set 2",
    cat: "coloring", origin: "new", lang: "EN",
    desc: "Nine new oval frames of retro cartoon line art: chimney escapes, tiptoeing, ice-skating and one very glossy heart.",
  },
  {
    dir: "generated", file: "lineart-minimal-v2.png",
    title: "Minimal Line Art — Set 2",
    cat: "coloring", origin: "new", lang: "EN",
    desc: "Six fresh single-weight outlines: the sly profile, the candy-cane paw, the chimney getaway feet and a heart growing three sizes.",
  },
  {
    dir: "generated", file: "color-by-number.png",
    title: "Color by Number",
    cat: "coloring", origin: "new", lang: "EN",
    desc: "Two numbered drawings — a heart in furry arms and Max with his gift — plus an eight-swatch legend for steady hands.",
  },
  {
    dir: "generated", file: "how-to-draw.png",
    title: "Learn to Draw — 6 Steps",
    cat: "coloring", origin: "new", lang: "EN",
    desc: "From two circles to a full-colour sly smile: a six-panel drawing lesson with light guide lines at every stage.",
  },
  {
    dir: "generated", file: "coloring-scene.png",
    title: "Whoville Coloring Scene",
    cat: "coloring", origin: "new", lang: "EN",
    desc: "A whole village to colour: crooked rooftops, a giant tree, lamppost garlands — and a gift delivery in progress.",
  },
  {
    dir: "generated", file: "infographic-heist-report.jpg",
    title: "Heist Report",
    cat: "posters", origin: "new", lang: "EN",
    desc: "A sequel infographic in the same vintage storybook style: the target, the disguise, the getaway, the turning point — and the takeaway.",
  },
  {
    dir: "generated", file: "poster-kindness-chart.jpg",
    title: "Grow Your Heart Chart",
    cat: "posters", origin: "new", lang: "EN",
    desc: "A December kindness chart in three heart sizes — seven blank days per heart to fill with stickers before Christmas comes.",
  },
  {
    dir: "generated", file: "poster-recipe-card.jpg",
    title: "Christmas Pudding Recipe",
    cat: "posters", origin: "new", lang: "EN",
    desc: "A vintage recipe card for the Who-feast pudding — ingredients, five steps and one green taste-tester eyeing the holly.",
  },
];
