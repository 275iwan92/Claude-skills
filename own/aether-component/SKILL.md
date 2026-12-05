---
name: aether-component
description: Use when creating, changing, proving or releasing an AETHER (DevLib2) component or object, or taking a component request from any app. Covers file wiring, size tokens, generators, tests, screenshot + lint engine, release, QC hand-off and usage counting.
---
# AETHER component playbook (Astra -> Galileo, 2026-12-05)
Repo ~/Herd/devlib2. Rules: its CLAUDE.md, docs/CONVENTIONS.md, ~/.claude/rules/main-coding-rules.md. Core never names an app. One writer per file set. Coding <= 45 min, aim 15; steps <= 20k tokens.

## RULE ZERO (Jo 2026-12-05: "components, not dependent into apps, and apps will be inheritance from your components")
- A component never depends on or names an app: no app name, route, table, business data, v1 skin or app-only wording. Data, labels and rules come in through props/config; generic defaults only.
- Apps inherit: they call the x-dl2 component, pass config, listen to its events, or extend the registered class (D.classes[name]) and theme with tokens in THEIR repo. They never copy or fork component code.
- A request that only fits one app becomes a generic option here, or stays as an override in that app. Prove with the independence check (list = 0).

## 0. Intake
Record requester, screens, planned number of uses; reply with ready / partial / missing. Search first: mem.py find; ls resources/views/components; grep D.register in src/js/components; docs/KONTRAK-KOMPONEN.md.
Latest Jo word beats older session notes: grep the requester's conversation log before building (a stale note said Start/Stop; Jo had since said information only).
Image first for a new look: one large image per view, Jo's OK, then code.

## 1. Files for a new component NAME (prefix = next free code, e.g. b07)
- src/js/components/bNN-NAME.js : (function(D){ class X extends D.Component { static defaults; constructor/render } D.register('NAME', X) })(window.Devlib2). Escape app text with D.h.esc; whitelist tone classes; app sends preformatted text; keep focus across re-render; pure helpers as static methods for tests.
- src/css/components/bNN-NAME.css : no literal rem sizes (ratchet test): calc(var(--dl2-space) * n) (0.25rem = 1), calc(var(--dl2-fs) * k). font-family var(--dl2-font). Cards in a grid: --dl2-stack:0px (global .dl2-card+.dl2-card margin).
- resources/views/components/NAME.blade.php : @props + array_filter into data-dl2-config (copy work-cards).
- test/bNN-NAME.test.mjs : copy test/b07-work-cards.test.mjs. docs/KONTRAK-KOMPONEN.md entry.

## 2. Build and test (this order)
node scripts/contextualize.mjs ; npm run build ; node scripts/gen-types.mjs ; node scripts/gen-inspector.mjs ; node --test ; node ~/.claude/tools/devlib2-independence.js --list

## 3. Proof
python ~/.claude/skills/aether-component/proof.py fragment.html  (screenshots 1440/1024/390 light+dark + ui-lint; paths printed). Read the images and compare with the reference.
- devlib2.js applies the system theme: the engine sets data-dl2-theme after load.
- Headless Chrome minimum width is 500: the engine uses an iframe for 390.
- ui-lint may misread color-mix() colours (suspected, unproven): confirm by eye and tell Iris.
- Contrast >= 4.5: success/danger/info solid fills are mixed 84% with black; warning uses dark ink.

## 4. Release
Commit own paths only, then node scripts/release.mjs patch|minor|major (timeout 600000). patch = bug fix; minor = new component/option; major = look changes. Release needs a clean src/.
- Seen once: build wrote a NUL byte into dist/devlib2.js (test 98 failed). Reset VERSION, run again; if it repeats tell Merlin (hardware).

## 5. After release
Tell requester (component + data shape), Bee (QC), Iris (UI/UX desktop/tablet then phone: rule 14), Faber (TMERP pin). Apps pin versions; live install needs Jo's yes.
Usage: count actual uses with a script, report unused, counts to MonA via Merlin.
