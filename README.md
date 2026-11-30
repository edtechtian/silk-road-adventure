# 丝绸之路大冒险 · Silk Road Adventure

**在线游玩 / Play:** https://edtechtian.github.io/silk-road-adventure/

**离线下载 / Offline:** [Silk Road Adventure.html](Silk%20Road%20Adventure.html) · [完整游戏压缩包 / Complete game package](Silk%20Road%20Adventure.zip)

A complete, offline Grade 6 PYP learning game in HTML, CSS, and vanilla JavaScript. There is no account, backend, package installation, analytics, or external runtime dependency.

## Open and play

**Double-click `Silk Road Adventure.html` and open it in a modern browser.** This portable file embeds the styles, all game code, and every SVG illustration. You can copy just this file to a school laptop or USB drive. An internet connection and a server are not needed.

Alternatively, open `index.html` and keep its sibling `content.js`, `core.js`, `app.js`, `styles.css`, and `assets/` folder together. Use current Chrome, Edge, Firefox, or Safari. JavaScript must be enabled. The map scrolls horizontally on phones; the current stop is brought into view automatically. Tablets and laptops show the full atlas where space permits.

If you want a local HTTP preview for development, run this from the game folder:

```sh
python3 -m http.server 8016 --bind 127.0.0.1
```

Then visit `http://127.0.0.1:8016`. This is optional. Stop the preview with Control-C.

## The learning journey

Start in 长安 Chang’an with 180 gold, 70 food, 80 water, 100 caravan condition, and five bundles of starter goods. Visit 敦煌 Dunhuang → 龟兹 Kucha → 撒马尔罕 Samarkand → 地中海沿岸 the Mediterranean region.

At each stop, use four tabs:

- **Explore:** illustrated place, geography, history, cultural connections, words, and a Chinese sentence.
- **Market:** buy/sell the eight goods and purchase food, water, and caravan care. Cargo holds 16 bundles. Each action trades one bundle. Selling pays 80% of the local buying price, rounded down. Supplies stop at 100.
- **Inquiry:** make one caravan decision, investigate an observation or cause-and-effect question, and write a reflection. Feedback invites another attempt. A reflection requires eight characters after trimming leading and trailing whitespace, in any language; grammar and the quality of the reasoning are not automatically graded. Discuss the reasoning with a teacher or classmate.
- **Chinese:** match a sentence to its meaning, or tap sentence fragments in order. Tap an assembled fragment to remove it. Learning cards show explicitly stored tone-marked pinyin, English, Japanese, and related vocabulary. The Chinese inquiry questions are also clickable.

To unlock the next destination, complete the decision, inquiry answer, reflection, and Chinese challenge at the current stop. A travel leg consumes 10 food, 14 water, and 6 condition. Resolve the random travel event before trading or completing tasks at the new stop. Events do not repeat within a journey's first four legs. If supplies prevent further travel, Market offers community assistance, even when no gold remains. Choices cannot permanently end the learning journey.

Visited stops remain available for reading. Their original decisions and inquiry answers remain recorded; they cannot be repeated to gain resources. Journals remain editable. Purchasing and selling is available only at the caravan's current location.

After the fifth stop, write four final reflections to complete the expedition. Achievements show completion, visited stops, vocabulary, inquiry challenges, realized trading profit/loss, and final reflections. Discovery points reward completed stops, collected words, journal writing, and final reflection. Wealth does not increase points.

Badge criteria: Brave Explorer = five visited stops; Smart Trader = three trades; Geography Explorer = Chang’an and Dunhuang inquiries; Cultural Ambassador = Kucha, Samarkand, and Mediterranean inquiries; Chinese Vocabulary Master = twelve collected words.

## Saving, journal export, and reset

Progress uses browser `localStorage` under `silk-road-adventure.v1`. It saves location, resources, cargo and its cost basis, previous stops, collected vocabulary, decisions, inquiry and sentence completions, reflections, journals, pending events, event outcomes, final reflections, and the pinyin setting. **Journal and reflection drafts save as you type.** A pending event returns after a refresh.

Use **Journal** to revisit any reached destination's entry. **Download journal** produces a UTF-8 text document with all entries, inquiry reflections, final reflections, collected vocabulary, event notes, and journey statistics. **Print journal** opens the browser print dialog, where you can print or save as PDF. The text export is a learning record, not an importable game backup.

Saving belongs to the browser profile and origin. Opening a copied file at a new path, switching browsers/devices, changing between file and HTTP, clearing browser data, or using private browsing can create a separate save or remove it. File-URL storage behavior varies by browser. The footer shows a warning if writing to storage is unavailable; gameplay continues and journal export still works. The app recovers from an invalid save without crashing. The invalid save remains untouched until you take a saving action.

To reset, open **Settings** (gear) → **Reset this journey**, optionally export first, then confirm **Reset journey**. This clears only this game's saved journey and never changes other learning apps.

## Edit the learning content

Edit **`content.js`**, then rebuild the portable HTML. This file keeps teaching content separate from game rules and UI.

| Content | Where to edit |
| --- | --- |
| 32 vocabulary entries | `vocabulary`: stable ID, Chinese, pinyin, English, Japanese, category, example, and example translations |
| Five Chinese challenges | `sentences`: Chinese, complete pinyin, English/Japanese, vocabulary IDs, optional ordered `fragments` |
| Chinese inquiry question cards | `inquirySentences`: complete pinyin and translations; Chinese text refers to each city's `inquiryZh` |
| Places and historical notes | `cities`: `intro`, `geography`, `history`, `culture`, `trade`, and `words` |
| Inquiry tasks | City `question`, `options`, zero-based `answer`, `feedback`, `hint`, `reflection`, `starter`, and learner `profiles` |
| Decisions | City `decision`: title, scenario, choices, resource effects, and learning consequence |
| Trading values | City `prices`: eight positive game prices in the same order as `goods` |
| Random travel events | `events`: Chinese title, pinyin, English scenario, choices, resource effects, and learning consequence |
| Final reflection | `finalPrompts` and `centralIdea` |

Use tone marks and correct word spacing. 龟兹 is **Qiūcí** in this historical place name. Pinyin and translations are explicit entries; there is no automatic pinyin generator, online translator, or speech service. When changing a sentence, update its pinyin, both translations, and any fragments together. Keep vocabulary IDs stable and all referenced IDs valid. If replacing the challenge structure, begin a fresh journey to avoid retaining old completions.

`core.js` owns progression, costs, prices, cargo calculations, choices, resource bounds, and save validation. `app.js` renders the interface and handles interactions. `styles.css` controls layout, print styles, focus indicators, and reduced motion. The original illustrations are local SVGs in `assets/`. Regenerate them with `python3 build_assets.py` if you edit the drawing source.

After editing sources:

```sh
python3 build_standalone.py
node tests/core.test.cjs
```

`build_standalone.py` uses only Python's standard library. Rebuild after **every** change to content, logic, styles, or art. Do not edit the generated portable file as your master source.

## Historical framing and classroom use

The central idea is: **The Silk Road connected people and civilizations through trade, travel, and cultural exchange.** Inquiry addresses geography and environment, trade and interdependence, cultural exchange, and perspectives and decisions. Learner profile feedback includes Inquirers, Knowledgeable, Thinkers, Open-minded, Communicators, and Risk-takers.

This is a fictional caravan journey inspired by Tang-era connections, compressing distance and time across five teaching stops. Actual Silk Roads were changing land and maritime networks, with goods often changing hands along different sections. Prices, resources, travel costs, and event outcomes are invented game mechanics, explicitly labeled in the game. Goods and their importance changed over centuries; the eight-good market is a simplified learning model.

Samarkand's blue-tiled panorama is symbolic of its later architectural heritage, **not a Tang-era reconstruction**. The city history panel and How to Play explain this distinction. Illustrations are schematic, original SVG artwork, not archaeological reconstructions or a geographical map to scale.

Useful teacher references (optional; opening them requires internet):

- [UNESCO Silk Roads Programme](https://www.unesco.org/en/silk-roads)
- [UNESCO: Silk Roads — Chang’an–Tianshan Corridor](https://whc.unesco.org/en/list/1442/)
- [UNESCO: Mogao Caves](https://whc.unesco.org/en/list/440/)
- [UNESCO: Samarkand — Crossroad of Cultures](https://whc.unesco.org/en/list/603/)

Suggested classroom rhythm: explore with a partner, explain a resource choice before selecting it, compare perspectives, then journal in Chinese with optional language support. Reflective answers need teacher or peer discussion; the game's completion checks are not an assessment of historical reasoning or Chinese proficiency.

## Verification

`tests/core.test.cjs` contains 15 passing, dependency-free regression checks: all five unlocks, final gates, trade accounting, resource bounds, cargo capacity, insufficient funds, decisions applying once, all seven events and every choice, the event-index-zero regression, low-resource assistance, vocabulary deduplication, save/load round trips, invalid storage, JavaScript syntax, and local assets.

An actual in-app-browser walkthrough completed all five destinations and reached 100%, exercising buy/sell, incorrect-answer retry, Chinese matching and ordering, decisions, reflections, journal persistence after reload, pending-event recovery after reload, final reflection, achievements, and UTF-8 journal download. The portable HTML was loaded and its embedded illustrations verified. Tablet and 390px phone layouts were inspected; the phone document fits its viewport while the map scrolls inside its own panel. See `tests/QA.md` for evidence and limits.
