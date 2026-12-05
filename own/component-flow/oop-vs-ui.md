# Object-Oriented Pascal vs modern UI components (Bootstrap / DevLib2)

Supporting information from Jo (2026-12-05), with Jane's corrections and design advice.

## Shared philosophy
| Idea | OOP Pascal | Web / UI component |
|---|---|---|
| Reusable and modular | unit / object / class (TButton, TWindow) | .btn, .modal, DateTime Picker |
| Inheritance | Ancestor -> Descendant with inherited / override | Base component -> variant (DateTime Picker -> Date-only, Time-only) |
| Encapsulation | fields and methods inside the type | data, behaviour and events kept inside the component |

## Differences
| Topic | OOP Pascal | Web / UI component |
|---|---|---|
| Form | Code in .PAS/.TPU units. Drawing on screen is done by frameworks (Turbo Vision, VCL), not by OOP Pascal itself | HTML (structure), CSS (look), JavaScript (behaviour) on the DOM |
| Inheritance style | Class inheritance: `type TChild = object(TParent)` | Composition, modifier classes, options; JavaScript `class extends` where behaviour is inherited |
| Lifecycle and memory | Manual: constructor Init / New(), destructor Done / Dispose() | Garbage collector plus lifecycle hooks (mount, render, destroy). Event listeners, timers and observers must still be released in destroy |
| Polymorphism | VMT / DMT with virtual and override | JavaScript method override with `super`, callbacks. CSS specificity only controls appearance, it is not polymorphism |

## Application to DevLib2 (AETHER)
Goal: Pascal architectural discipline (clear Ancestor -> Descendant hierarchy, no duplicated code) in web components. "Much lighter than conventional Bootstrap" is a hypothesis until measured (file size, render time, duplicated code).

## Design principles (advice)
1. Inheritance at most 2 levels (Ancestor -> Descendant). Long chains let one parent fix break many children.
2. Light variants use options, not a new descendant: Date-only / Time-only = `mode: date | time` on DateTime Picker.
3. Make a descendant only when behaviour really differs; otherwise compose components.
4. Every component has a tested `mount` and `destroy`.
5. The contract matters more than syntax: state what is published, what may be overridden and what is internal.
