# drafts/

Transcribed or newly sourced texts that have **not yet been proofread**. Nothing here is
`\input` by the books (`stotras.tex`, `stotras-sangrahah.tex`) or the compilations, and the website sync reads only
`stotras/*/*.tex`, so files here are not published.

**Promoting a file.** Proofread it against its source and resolve its `% ?` comments. Then
move it to the right `stotras/<deity>/` folder, fix its `% !TeX root` line (`../../shloka.tex`)
and add it to `stotras.tex` (the full list, for `स्तोत्रमहोदधिः`) or a compilation. The list for
`स्तोत्रसङ्ग्रहः`, `stotras-sangrahah.tex`, is closed.

Readings are as received or as printed, with no emending. Doubtful spots carry `% ?`
comments, and variants are `%` comments under their verse.

| File | Source | Suggested home |
|---|---|---|
| `RuchikritaPitriStotram.tex` | Garuḍa Purāṇa, Ācāra 1.89.13–60 (parallel Mārkaṇḍeya 96–97) | `stotras/other/` |
| `HanumadDvadashanamaStotram.tex` | not traced; current in various sources | `stotras/hanuman/` |
| `SnanaKaleSmaraniyaMantrah.tex` | per-verse notes (Skanda, Devībhāgavata, Garuḍa) | `stotras/dhyanam/` or a shared snāna include |
| `agni-sahasranama/` | «अग्निसहस्रनामस्तोत्रम् अग्नि-अष्टोत्तरशतनामस्तोत्रं च», साम्बदीक्षित, Śrī Kāmakoṭi Kośasthānam, Madras, 1973 (published with the permission of Kāmakoṭi Prakāśanam) | stotras: a new `stotras/agni/`; Gaṇapati stava and aṣṭaka in `stotras/ganesha/` |

`agni-sahasranama/` also holds:
- `transcription/`: the page-by-page transcription of the scans, which is the reference for proofreading.
- `agni-sahasranama-index.tsv`: the booklet's alphabetical index (name, śloka, Ṛgveda reference).
- `index_vs_1000_mismatches.txt`: index entries checked against the nāmāvali (in
  namavali-manjari `drafts/Agni_1000.tex`). The mismatches are proofreading leads.
