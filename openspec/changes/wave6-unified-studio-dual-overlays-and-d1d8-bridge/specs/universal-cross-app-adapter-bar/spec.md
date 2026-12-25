## Purpose
Connect the Unified Studio and all hosted 3D/pose/cloth/video sub-labs via one non-destructive Universal Transfer Bar (`hb_universal_dock.js`) while keeping all 8 upstream GitHub forks 100% untouched on `main`.

### Requirement: Four-Transport Universal Transfer Bar Across All Hosted Tools
Every hosted studio and sub-lab page MUST mount `hb_universal_dock.js` supporting `Copy/Paste JSON Clipboard`, `Download/Load File`, 1-click zero-file `Jump to Hosted App` (`localStorage` + `BroadcastChannel`), and `#hb1=` URL hash permalinks using `hb-universal-character-envelope/v1` with zero custom commits to the 8 upstream forks.

#### Scenario: One-click live character jump from Unified Studio to PoseForge or THREE-XPBD
- **GIVEN** a morphed and posed character in `/studio/?char=14c-gellica`
- **WHEN** the user selects `Jump to Hosted App -> PoseForge` (or `THREE-XPBD`)
- **THEN** the target hosted page opens and immediately hydrates the active character envelope from the shared browser bus without manual file saving or uploading.
