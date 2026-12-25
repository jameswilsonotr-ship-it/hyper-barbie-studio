# How to Extract & Reassemble the Full-Glory 70-Page PDF

This folder contains the **full-resolution ("full glory")** 70-page Hyper Barbies 3D Handbook PDF with **deduplicated shared font streams** and native-resolution Q95 4:4:4 image plates. Because Google Drive uploads over ~7.5 MB hit an API limit (`HTTP 413`), the single **22.10 MB** PDF is stored as **4 standalone sequential `.zip` shards** (each `<= 5.53 MB`, `ZIP_STORED` so they open cleanly in Zip Explorer and standard extractors).

- **Reassembled PDF Filename:** `HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf`
- **Exact Size:** `23,177,301` bytes (`22.10 MB`)
- **Total Pages:** `70`
- **Expected SHA-256:** `29f48a2a76ea2e7953f6c15e9966091cab9c52730d3e75a188d4cdd07ff1b9a7`
- **Manifest JSON:** `HB_3D_HANDBOOK_FULL_GLORY_SHARDS_MANIFEST_2026-12-24.json`
- **Readable Markdown Companion:** `HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_2026-12-24.md`

---

## Shard Inventory

| Shard | Zip Archive | Zip Size | Inner Part File | Inner Part Bytes | Zip SHA-256 (prefix) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `01/04` | `HB_3D_HANDBOOK_FULL_GLORY_SHARD_01_OF_04.zip` | 5.53 MB (`5,800,308` B) | `HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part001` | `5,800,000` B | `c1754dc93e351db4…` |
| `02/04` | `HB_3D_HANDBOOK_FULL_GLORY_SHARD_02_OF_04.zip` | 5.53 MB (`5,800,308` B) | `HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part002` | `5,800,000` B | `123c3228c4daab30…` |
| `03/04` | `HB_3D_HANDBOOK_FULL_GLORY_SHARD_03_OF_04.zip` | 5.53 MB (`5,800,308` B) | `HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part003` | `5,800,000` B | `da93255fb10bc466…` |
| `04/04` | `HB_3D_HANDBOOK_FULL_GLORY_SHARD_04_OF_04.zip` | 5.51 MB (`5,777,609` B) | `HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part004` | `5,777,301` B | `9b43cccc27cdfe1c…` |

Full per-shard and per-part SHA-256 checksums are recorded in `HB_3D_HANDBOOK_FULL_GLORY_SHARDS_MANIFEST_2026-12-24.json`.

---

## Step 1: Extract All 4 Shards (Pick Any Tool)

- **Google Drive Zip Explorer / Android:** Download or open each `.zip` file (`01_OF_04` through `04_OF_04`) and extract the single `.part00X` file inside each into the same folder.
- **macOS / Linux Terminal:**
  ```bash
  for z in HB_3D_HANDBOOK_FULL_GLORY_SHARD_0*_OF_04.zip; do unzip -o "$z"; done
  ```
- **Windows PowerShell:**
  ```powershell
  Get-ChildItem HB_3D_HANDBOOK_FULL_GLORY_SHARD_0*_OF_04.zip | ForEach-Object { Expand-Archive $_ -DestinationPath . -Force }
  ```

---

## Step 2: Join the 4 `.part00X` Files Back Into One PDF

- **macOS / Linux Terminal:**
  ```bash
  cat HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part001 \
      HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part002 \
      HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part003 \
      HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part004 \
      > HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf
  ```
- **Windows Command Prompt (`cmd`):**
  ```cmd
  copy /b "HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part001"+"HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part002"+"HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part003"+"HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part004" "HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf"
  ```
- **Windows PowerShell:**
  ```powershell
  Get-Content -Encoding Byte -ReadCount 0 HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part001,HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part002,HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part003,HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf.part004 | Set-Content -Encoding Byte HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf
  ```

---

## Step 3: Verify Bit-for-Bit Integrity (Optional)

- **macOS / Linux:**
  ```bash
  sha256sum HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf
  # Must match: 29f48a2a76ea2e7953f6c15e9966091cab9c52730d3e75a188d4cdd07ff1b9a7
  ```
- **Windows PowerShell:**
  ```powershell
  Get-FileHash HYPER_BARBIES_3D_VERTEX_34_REGION_TILES_BONE_KITS_AND_DECISION_HANDBOOK_FULL_GLORY_2026-12-24.pdf -Algorithm SHA256
  # Must match: 29f48a2a76ea2e7953f6c15e9966091cab9c52730d3e75a188d4cdd07ff1b9a7
  ```
