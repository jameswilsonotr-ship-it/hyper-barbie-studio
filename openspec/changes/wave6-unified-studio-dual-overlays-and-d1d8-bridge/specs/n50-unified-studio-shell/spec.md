## Purpose
Provide a single, simplified, data-driven 3D Studio WebGL shell (`/studio/`) that scales from 21 to 100+ character profiles via JSON registry files without HTML/JS rewiring while preserving backward-compatible `/wave-5/` and `/sisters/<slug>/` routes.

### Requirement: Data-Driven N=50+ Character Registry Without HTML Rewiring
The studio shell MUST load all character profiles, lock flags, heights, skin hexes, and version snapshots dynamically from `site/data/characters_registry.json` and local IndexedDB sandbox clones so adding profiles #22 through #100+ requires zero HTML or JavaScript code edits.

#### Scenario: Onboarding a new sister cohort via JSON entry
- **GIVEN** a new character profile entry `#22` through `#50` appended to `characters_registry.json`
- **WHEN** a user navigates to `/studio/?char=<new_id>`
- **THEN** the studio hydrates her height, skin hex, 36 body morphs, dual overlay policies, and 0.1 mm anthropometry table automatically with zero new HTML files.

#### Scenario: Legacy URL backward compatibility
- **GIVEN** an existing bookmark to `/sisters/14c-gellica/index.html` or `/wave-5/index.html`
- **WHEN** the browser loads that route
- **THEN** the page routes seamlessly into the unified studio shell pre-selecting the requested character and preserving all functionality.

### Requirement: Five-Tab Preset-Card-First Control Drawer and Frozen Baseline Guard
The studio UI SHALL organize all controls into 5 consistent right-rail tabs (`Identity & Scale`, `Body 36`, `Snap-Ons Slot A & Slot B`, `Pose & Cloth`, `Adapters & D1-D8`) showing 1-click anatomical preset cards above collapsible `0.00-1.00` fine-tune sliders, and MUST enforce read-only immutability on `14A Angela` while allowing 1-click cloning into unlocked sandboxes.

#### Scenario: Attempting to edit frozen 14A Angela baseline
- **GIVEN** `14A Angela` (`frozen: true`) is active in `/studio/?char=14a-angela`
- **WHEN** the user attempts to drag a morph slider or attach Overlay Slot A or Slot B
- **THEN** all mutation controls remain locked read-only and the UI offers a 1-click jump to `14C Gellica` or `+ Clone to Unlocked Sandbox`.
