# Project Component & Screen Contracts

Auto-populated during Phase 0 Bootstrap and refined as you design.
Always clone real production frames listed here instead of redrawing from scratch.

## Representative Screens Sampled in Phase 0
| Screen Role | Page ID | Node ID | Viewport | Visual Notes Captured in `style-profile.md` |
| :--- | :--- | :--- | :--- | :--- |
| _Home / Dashboard_ | `0:1` | `TBD` | `375×812` | _—_ |
| _Core Detail / Workspace_ | `0:1` | `TBD` | `375×812` | _—_ |
| _Native Modal / Sheet_ | `0:1` | `TBD` | `375×812` | _—_ |
| _Empty / Error State_ | `0:1` | `TBD` | `375×812` | _—_ |

> Phase 0 discovery scans top-level frames across all loaded pages. Keep both
> `pageId` and `nodeId`; node IDs alone are not enough to safely locate clone sources.

## Key Production Screens (Clone Sources — Do Not Mutate)
| Screen Name | Page ID | Node ID | Viewport | Key Business Fields to Preserve |
| :--- | :--- | :--- | :--- | :--- |
| _Example: Home_ | `0:1` | `TBD` | `375×812` | Status bar, Header/Search bar, Primary feed/table, Bottom tab bar |

## Master Components
| Component Name | Page ID | Node ID | Notes / Usage |
| :--- | :--- | :--- | :--- |
| _Example: Primary Button_ | `TBD` | `TBD` | — |

## Key Business Flows & Navigation Contracts
| Entry Trigger | Expected Destination / Action | Edge States to Handle |
| :--- | :--- | :--- |
| _Example: First-login modal CTA_ | _Claims pack -> shows claimed feedback -> routes to shopping/target page_ | _Already claimed, network retry, dismiss_ |

## Empty, Error & Feedback State References (`UNIV-004`)
- **Pattern Defined In**: `./style-profile.md` (Section 3)
- **Reference Component IDs**: `TBD`
- **Hard Constraint**: Match the host product's exact visual medium (flat vector / minimal line icon / pure typography / etc.) and never introduce conflicting aesthetics.
