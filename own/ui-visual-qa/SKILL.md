---
name: ui-visual-qa
description: Use for ANY UI/UX work (screens, mockups, components, layouts, "tampilan", "desain", warehouse map, dashboards). Reference-driven build, screenshot comparison, and an automatic lint for overlapping, clipped, tiny or low-contrast text. Jo rates UI built from descriptions "SANGAT JELEK" next to ChatGPT mockups; this skill is the fix.
---
# ui-visual-qa

## Rule
UI is never done without (1) a reference, (2) `ui-lint` result with zero layout defects, (3) a screenshot compared side by side with the reference. Never write "not tested" for a screen.

## Workflow (max 3 fix rounds, then show Jo)
1. **Image gate (Jo: show the design image first, then code).** No PHP/JS/production CSS before Jo has approved an image of the screen. If Jo gave an image, it is the target. If not, YOU make 2-3 static preview mockups (plain HTML/CSS rendered to a screenshot, or an inline widget), run the lint on them, and show them to Jo; never answer with only a list of sections and never ask Jo to fetch the image. Wait for his choice only on this screen, and keep working on other tasks.
2. **Spec in 10 lines**: list every section of the reference (header, KPI cards, tabs, main area, side panel, legend, actions) + colors + sizes. Missing sections are the usual reason a screen looks poor.
3. **Build** from DevLib2 components/tokens (`x-dl2::*`); no loose hex values or fixed-px text inside grid cells.
4. **Render** at 1440, 1024, 390 px and screenshot each. File pages cannot run scripts in the built-in browser: serve over http (`node` http server or the dev site).
5. **Lint**: inject `scripts/ui-lint.js` with the browser javascript tool, then read `window.uiLint()`. Targets: `text-overflows-box`, `text-clipped`, `text-overlap`, `short-label-wraps`, `tiny-text`, `page-h-scroll` = 0; `low-contrast` ratio >= 4.5; `small-target` >= 24 px.
6. **Compare** screenshot vs reference: sections present, hierarchy, spacing rhythm, colors, density, states. Fix, repeat.
7. **Show** Jo the screenshot next to the reference.

## Design rules (numbers, not adjectives)
- Spacing 4/8/12/16/24/32. Radius 12 cards, 8 controls, 999 pills. Shadow `0 1px 2px rgba(16,24,40,.06), 0 4px 12px rgba(16,24,40,.06)`.
- Jo 2026-11-26 (angry, again): "SELALU DESIGN KAMU FONT NYA KECIL DAN BANYAK SPACE". Body text min 16px; never a narrow card floating in empty space; fill the width.
- Type (Jo: bigger font, tighter spacing, easier to read, as in ChatGPT's version): page title 32-36 px bold; KPI value 32-36 px bold; table primary text 16-17 px semibold; body 15-16 px; secondary/labels 13 px (never below 12); weights 400/600/700; line-height 1.3; dark text on light, secondary gray >= 4.5:1 contrast. Tighter space: card padding 16-20 px, table row 56-64 px, gaps 12-16 px; make text bigger, not the whitespace.
- Color: one primary, three status colors (green/amber/red), neutral grays; page bg `#f4f7fb`, cards `#fff`, dark navy sidebar.
- Page shape: title + one-line subtitle + context controls; KPI cards row (40 px icon tile, 12 px muted label, 24-28 px bold value); pill tabs; main area + 360 px right detail panel; footer legend and hint.
- Grids and maps: `grid-template-columns: repeat(var(--cols), minmax(0,1fr))`, `aspect-ratio`, `container-type: inline-size`, font `clamp(10px, 2.2cqw, 14px)`; one-line labels (`L01-04`, `nowrap`); stack count as a corner chip, never inline; zone title in a header bar with ellipsis + `title`; every state color matches the legend exactly.
- `min-width: 0` on flex/grid children; truncate with ellipsis, never let text escape its box.
- Detail panel: illustration, key-value list, status pill, item cards with drag handle, one full-width primary action, outline secondary actions.

## Visual layer checklist (learned 2026-11-25 from Jays "Perawatan AC": Claude v1 vs ChatGPT; images in cases/)
Claude v1 had the right structure and clean data, but looked flat. ChatGPT added a visual layer. Every screen needs ALL of these before it is shown to Jo:
1. Icons: a 16-20 px line icon (one set, stroke 1.75, e.g. Lucide/Tabler inline SVG) on every nav item, KPI, tab, button, status chip, table column date/place. Never a plain square or letter tile as placeholder.
2. Figure/ground: tinted page background (soft blue gradient), white cards with radius 16-20 and layered soft shadow. White on white with a hairline border looks flat.
3. KPI cards tinted by meaning (blue/amber/red/green soft gradient) with a 40-48 px icon disc, value 28-32 px bold, and one decorative element at the right (mini chart or product illustration).
4. Domain imagery: product thumbnail or simple SVG illustration in the detail panel and sidebar footer (building/warehouse); empty sidebar space is filled, not left blank.
5. Table rows: leading icon tile, pin icon before place, calendar icon before dates, status chip with icon, row action menu (three dots), progress bar under the date in the risk color.
6. Tabs: icon + label + count in parentheses; search field at the right end of the tab row.
7. Top bar: page icon next to the title, notification bell, avatar. Sidebar: brand subtitle, gradient background, active item with icon and filled pill.
8. History/list items: colored icon circles (green check, red wrench) instead of plain dots; action buttons carry icons; primary button full width.
Keep from Claude v1: exact data, readable table, no overflow (ui-lint 0).

## Pitfalls found while building the sample (2026-11-25, cases/iac-maintenance-sample.html, lint 0 at 1440/1024/390)
- CSS class names collide (a dropdown class and a selected-row class were both `.sel` and wrecked the table): prefix component classes.
- Table cells need `white-space:nowrap` and explicit column budget (unit 180, area 100, date 130, status 110); wrap the table card in `overflow-x:auto` for phones.
- Grid/flex children need `min-width:0`, otherwise one wide table pushes the whole page sideways.
- Chip text colors on tinted chips must be dark shades (green #166534, amber #9a4607, red #b91c1c) to reach 4.5:1; primary blue start #2563eb, not #2f7bff.
- Headless runs open windows that flash on Jo's screen (Jo asked "intruder?"): launch Chrome from PowerShell with Start-Process -WindowStyle Hidden -Wait, close the http server after, and kill your own headless/remote-debugging Chrome/Edge when done.
- Headless check without the browser pane: serve over http, `chrome --headless=new --screenshot=out.png --window-size=1440,1060 URL`; lint via a copy of the page that appends ui-lint.js and prints `window.uiLint()` with `--dump-dom --virtual-time-budget=3000`.
- Illustrations: hand-drawn SVG objects (AC, vehicles, boxes) look amateur next to a rendered image. Take the object from the image Jo approved (crop it with a CSS background-position page and a headless screenshot, `mix-blend-mode:multiply` + radial mask to drop the white), or ask for a rendered asset; use SVG only for icons and simple shapes.

## Learned from ChatGPT v2 (cases/iac-maintenance-CHATGPT-TARGET-v2.webp)
- Product thumbnail in every table row (white tile with soft shadow), not an icon.
- Detail panel header = blue gradient band with the product popping out of it and overlapping the body; title white, status chip white on the band.
- Page background has soft light glows (radial gradients), sidebar bottom shows a photo of the building with a tagline, KPI cards carry a ghost icon (calendar, wrench) at 20% opacity.
- Month navigation arrows beside the schedule title. Crop photos/objects from the approved image; keep text real HTML.

## Elegant and professional (Jo, 2026-11-25: "next time you must be more elegant and more professional")
- Restraint: one primary blue, status colors only for status, at most 3 tints per screen; no decoration that carries no meaning.
- Alignment: one grid, columns and baselines line up across cards; equal gutters (16/24); same radius and shadow family everywhere.
- Consistency: one icon set and stroke weight, one chip style, one button height (44-52), numerals right-aligned in tables.
- Hierarchy: one focal point per screen; titles bold, labels muted; no more than 3 font sizes per card.
- Polish: hover/focus/selected states, empty and loading states, no clipped photo edges (feather or crop clean), real data lengths.
- Review as a stranger: if it looks like a template, remove an element before adding one.

## IRIS RULES: Jo's UI/UX design rules (2026-12-02, permanent, Jo: "PUT AS RULES FOR IRIS, UI UX DESIGN")
1. COLORFUL: coloured section icons/headers, tinted states; red/green only for status.
2. ALWAYS REDUCE THE GAP (empty space): tight 6-8 px gaps, dense multi-column grids, results/side panels beside the form, not below it.
3. WHOLE SCREEN VISIBLE, NOT SCROLLING: target = normal laptop/desktop about 1360 wide, assume 1366x768 = about 1360 x 650 visible; also check 1440 and 1024. Report page height vs viewport.
4. PROPER FONT SIZE: body 14-16 px, labels never below 13 px, controls 32-36 px. Reduce gaps, never shrink the text to fit. Report the smallest font used.
5. WIREFRAME FIRST: simple line wireframe for Jo to check; render properly only after Jo says it is right (saves tokens).
6. A reference image from Jo is the target (measure it); an image Jo calls an "alternative" is a direction for density and colour, not an exact copy; do not copy its text mistakes.
7. Sales-facing screens never show cost breakdown or process sequence (back-office).

## IRIS DESIGN CRITERIA (from Galileo's framing guide of Jo's good example, 2026-12-02; every UI delivery is scored against these)
Source: side-session-notes/local_4ca9f6bf-.../galileo-rdp-framing-guide.md. Copy the STRUCTURE, not the text mistakes.
C1 Zoning: one zone = one theme = one hue (max 6-7 zones, max 4 hues); header band strong, body tint 10-15%; hue = WHERE, saturation = HOW IMPORTANT; red/green = state only.
C2 Answer/summary card in a FIXED right column (about 23% width) beside the form, never below it; form block about 75% as 3 aligned columns, labels above inputs.
C3 Vertical budget FIRST (before styling): rows x (label 16 + control 32 + gap 6) <= 650 at 1360; breadcrumb + title in one line; move low-value text (email body, notes) to a 2-line preview or drawer.
C4 Type scale: 5 sizes only (about 26 / 20 / 17 / 15 and the smallest >= 13); numbers bold and 1-2 steps larger than labels; never below 13 px.
C5 Spacing: gaps 6-8 px at 1360, card padding 12-16, controls 32 px, table rows about 34 px, 3 shared vertical alignment edges for all field rows; numbers right-aligned in summaries, centred in price tables.
C6 Child lists (parts, finishing, tiers) = compact table or button+input pairs, actions as coloured icons (blue pencil, red bin).
C7 Money/result region: amber, bold blue figures, delta colours, ONE saturated primary CTA placed bottom-right or in the summary column (not bottom-left).
C8 Icons only on section headers and key fields (not on every label); illustrations only in empty corners and only if the budget allows.
C9 Automation fields: tinted input + chip >= 12 px (star or "otomatis"); same marker everywhere.
C10 One date format per screen; no repeated labels (title vs badge, Status vs Status:).
Every delivery reports: page height vs viewport, smallest font, count of zones/hues, and a one-line pass/fail per criterion C1-C10.
C11 Edge accents (Jo 2026-12-02, example jo-formasi-accents-example.webp): add SUBTLE visual accents at the EDGES to make the interface more appealing: soft gradient on the header band, small flat illustrations or tinted icons in the empty corners of the header and of panel headers (workers, calendar, boxes), soft shadows under cards, coloured icon tiles on toolbar buttons. Accents live only in empty corners/edges, never take space from content, never reduce text below 13 px, never push the page over the viewport (drop an accent before dropping a gap or a font size). Inline accents must be cheap (SVG/CSS, no heavy images). Report them in the C1-C11 line.
C11b (Jo 2026-12-02: "Visual accent bervariasi tergantung pada kondisi module"): the accent theme VARIES PER MODULE and per condition, it is not one fixed decoration. Pick the motif from the module's world: HR/Shift = workers, calendar, clock; Sales = packaging boxes, products, envelopes; Production/PPIC = machines, gears, sheets; Purchase = trucks, documents; Warehouse/Inventory = pallets, racks; Finance = coins, charts. Condition-based accents are allowed (e.g. crash = red warning accent, approved = green check accent, empty state = calm illustration). Keep one motif per module so the module is recognisable; list the motif in the C1-C11 report.
C12 Dark mode (Jo 2026-12-02: the light Formasi V3 is nice; in black the colours must be adjusted "so harmony and nice"): every screen needs a DESIGNED dark theme, not an inversion and not the light pastel tints on black. Rules: keep the same hue per zone and per shift (S1 blue, S2 amber, S3 violet), but rebuild each tint as a deep, low-saturation surface of that hue (about L 18-26 percent), text and icons in light tints of the hue (contrast >= 4.5:1), one dark page background with slightly lighter card surfaces (3 elevation steps), borders as hue at 30-40 percent alpha, red crash and green FULL kept clearly readable but less neon, accents/illustrations toned down. Deliver a dark render next to the light one at 1360 x 650 and report the C1-C11 line for both; compare against the light version for the same hierarchy (the eye must still see header band, KPI tiles, crash first).
C13 Capacity first, then tabs (Jo 2026-12-02: "Define resolution first... make sure how many components will be added. If not enough use tab inside the page"): step 1 fix the target resolution (default 1360 x 650 visible; check 1440 x 900, 1024 x 768). Step 2 count components and their minimum sizes and compute capacity (at 1360 x 650: about 590 px usable height after the header = about 10 field rows of 54 px; 3 form columns + 23% summary column = about 30 fields plus the summary). Step 3 if over capacity, group the sections into TABS inside the page; summary, status and primary button stay outside the tabs, always visible. Never scroll, never shrink text below 13 px, never cut a field.
C13b Group and prioritise before layout (Jo 2026-12-02): (a) GROUP the components first (by meaning: header/product, quantity, part and artwork, finishing, packaging, result); (b) mark every component MUST (user needs it to finish the task: always visible) or OPTIONAL (inside a tab, drawer or "more"); (c) only then lay out: MUST items first, each group becomes one tab when the groups do not fit together; show a badge on a tab that has missing required data. Output of every screen spec: table component -> group -> MUST/OPTIONAL.
