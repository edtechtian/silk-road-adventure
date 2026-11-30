# Silk Road Adventure — verification record

Date: 26 November 2026. Tested against the delivered vanilla-JavaScript sources and generated portable HTML.

## Automated rules and content

Command: `node tests/core.test.cjs`. Result: **15 regression tests passed**. No npm packages required.

Checks cover five sequential destination unlocks, all completion gates, four travel legs, nonrepeating random events, exact resource costs, capped supplies, every event/choice effect, average-cost trading profit and loss, cargo limits, invalid quantities and insufficient gold, decisions applying once, community assistance, word deduplication, save/load round trips, pending event zero, invalid/unavailable storage, complete translated content fields, valid vocabulary references, JavaScript syntax, and local assets.

Each of the six SVG files also passed XML parsing. An HTML audit confirmed the standalone file has four inline scripts, inline CSS, and no external script, stylesheet, or image dependencies. The SVGs are embedded data URLs. Opening optional reference hyperlinks is the only feature that requires internet.

## Actual browser walkthrough

Used the in-app browser and an isolated `localhost` save separate from the `127.0.0.1` preview.

| Check | Observed result |
| --- | --- |
| New journey | Chang’an accessible; later destinations locked; 180 gold and starting resources displayed |
| Trade | Bought silk for 12 and sold it for 9; gold correctly became 177; cargo returned to its prior count |
| Inquiry retry | Wrong answer showed a thinking hint; another answer could be chosen |
| Chinese challenges | Completed three meaning matches and two ordered-fragment tasks |
| Chinese reflection | Typed original Chinese reflections; saved without grammar scoring |
| Decisions | Each destination recorded one choice and explained its consequences |
| Travel | Reached Dunhuang, Kucha, Samarkand, and Mediterranean in order |
| Pending event after refresh | Reloaded the first sandstorm event; the same unresolved event returned |
| Event outcomes | Resolved sandstorm, cultural exchange, oasis, and blocked-route events during the walkthrough |
| Journal persistence | Wrote Chinese in Chang’an, refreshed, reopened Journal, and saw the exact saved entry |
| Final reflection | Saved four Chinese responses; completed expedition at 100%, five destinations and five inquiry challenges |
| Achievement | Correct learning statistics, realized trading loss of 3 gold, learner badges, and final responses displayed |
| Journal download | Download completed; file was read back as UTF-8 and checked for 100%, 5/5, the Chinese journal, and all final answers |
| Vocabulary | Opened a silk card and its example sentence; Chinese, tone-marked pinyin, English, Japanese, and linked words displayed |
| Mobile notebook | Collected 地中海 and searched for it in the notebook at 390px |
| Inquiry sentence card | Opened the final Chinese inquiry question; complete pinyin and both translations appeared |
| Settings and reset confirmation | Pinyin preference survived reload; reset opened a confirmation; cancel preserved 100% completion |
| Portable HTML | Loaded successfully; all displayed SVG images were embedded and fully loaded |

## Responsive and visual checks

The browser host constrained direct viewport resizing, so `responsive.html` and `desktop.html` supply real iframe layout viewports for repeatable checks. They are development aids, not part of the student flow.

- Desktop: 1366 CSS pixels; document scroll width 1366; illustrated map width 954; no horizontal page overflow. Full map, supplies, tools, and current-stop card are visible together.
- Tablet: 720 CSS pixels; document scroll width 720. Map, current-stop information, and tabs adapt to the stacked layout.
- Phone: 390 CSS pixels; document scroll width 390. All four resource cells fit their columns. The map scrolls horizontally within its own region, and the current destination is scrolled into view. Vocabulary and notebook cards fit inside the phone frame.
- Screenshots: `preview.jpg` (desktop game), `achievement.jpg` (completion), `mobile.jpg` (phone notebook). `desktop.jpg` preserves the desktop QA framing.
- Keyboard features implemented: native buttons/links/inputs, dialog Escape behavior, visible focus rings, a skip link, and arrow/Home/End navigation between destination tabs. Reduced-motion preferences disable transitions.

## Limits of verification

- Direct `file://` navigation is blocked by the browser automation environment. The identical portable HTML was tested over localhost, and its lack of runtime network dependencies was audited. Opening the file directly remains a manual browser check. Storage behavior for file URLs varies by browser and is documented in the guide.
- No physical tablet or phone hardware was used; layouts were checked in actual 720px/390px browser documents.
- UTF-8 text export was exercised. Print styles and the print control are implemented; a physical printout and print-to-PDF were not verified.
- One `MutationObserver.observe` error appeared in the browser tool's log capture without an application source URL. The shipped game contains no MutationObserver code, and no corresponding gameplay failure was observed. A completely clean browser-tool console is not claimed.
- Open reflections receive completion checks and prompts, not semantic grading. Pinyin and translations are explicit authored content, not independently certified language assessment. Teacher discussion remains central.
