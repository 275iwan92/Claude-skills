---
name: component-flow
description: Use when anyone requests, builds, receives, extends, tests or QCs a shared AETHER (DevLib2) component. Jo's component development workflow with the correct process terms and Object-Oriented (Object Pascal) terms - requester, ancestor, descendant, inherited, override, UAT, QC, sign-off.
---

# Component development workflow (all team members)

Jo, 2026-12-05: "Make that as a skill for you and all teams". Applies to every requester (Sora, Clara, Maya and others).

## Flow
1. Requirement request: requester asks Astra.
2. Analysis and planning (Astra): reuse check (memory, AETHER), estimate, planned number of uses.
3. Development: Galileo codes, Iris helps with UI/UX, colour, themes. Result is the ANCESTOR component.
4. UI/UX review (Iris): desktop/tablet, then smartphone, with screenshots.
5. Release and handover: Astra delivers the version to the requester.
6. Integration: requester builds the DESCENDANT (inherits, overrides, sets properties).
7. User acceptance test (requester). Rejected: back to Astra (step 3). Accepted: requester informs Bee.
8. Quality control (Bee). Fail: rework (step 3), then acceptance test again.
9. Final sign-off: Bee reports to Faber, Faber reports to Jane.
10. Production deployment: only with Jo's yes.

Questions, previews, look approval, revisions and priority go to the REQUESTER, not to Jo (unless Jo is the requester). Schema change, live install, delete, publishing and money always need Jo's yes.
Details of building and releasing: skill `aether-component`.

## OOP terms (concepts; AETHER is web code, not Pascal syntax)
| Term | Meaning for the team |
|---|---|
| Ancestor | Base component in AETHER |
| Descendant | The requester's derived component inside the app |
| inherited | Use the ancestor behaviour, then add to it |
| virtual / override | Behaviour the descendant may replace without editing AETHER |
| abstract | Part the descendant must supply |
| published | Properties set at design/configuration time |
| protected / private | For descendants only / internal only |
| constructor / destructor | Mount / clean-up of the component |
| fields / methods / Self | Data / behaviour / the current instance |
| unit | One module file with a public interface and a hidden implementation |

Pascal note: `override` is Object Pascal/Delphi; Turbo Pascal 5.5-7.0 redeclares the method as `virtual` and names constructor/destructor Init/Done (Delphi: Create/Destroy).

## Supporting information
Read `oop-vs-ui.md` (this folder) when designing a component or deciding between inheritance, options and composition: OOP Pascal vs Bootstrap / DevLib2, and the design principles.

## Rules
- The ancestor never knows its descendants: components never depend on apps.
- A general defect or need is fixed in the ancestor (back to Astra). An app-specific need is an override in the descendant.
- Never copy ancestor code into the app.
- One writer per file set.
