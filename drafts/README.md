# drafts/

Transcribed or newly sourced texts that have **not yet been proofread**. Nothing here is
`\input` by the books (`stotras.tex`, `stotras-sangrahah.tex`) or the compilations, and the website sync reads only
`stotras/*/*.tex`, so files here are not published.

**Promoting a file.** Proofread it against its source and resolve its `% ?` comments. Then
move it to the right `stotras/<deity>/` folder and add it to `stotras.tex` (the full list, for `स्तोत्रमहोदधिः`) or a compilation. The list for
`स्तोत्रसङ्ग्रहः`, `stotras-sangrahah.tex`, is closed.

**Folders** mirror `stotras/` (`drafts/rama/`, `drafts/krishna/`, …), so promoting a file is
`git mv drafts/rama/X.tex stotras/rama/X.tex` plus its line in `stotras.tex`, then `python3 scripts/indices.py`.
The `% !TeX root` line is already right. All new stotras start here; there are no long-lived branches.

`proof.tex` sets the drafts listed by deity below as one PDF for proofreading: `latexmk -xelatex drafts/proof.tex`, from the root.

Readings are as received or as printed, with no emending. Doubtful spots carry `% ?`
comments, and variants are `%` comments under their verse.

| File | Source | Suggested home |
|---|---|---|
| `RuchikritaPitriStotram.tex` | Garuḍa Purāṇa, Ācāra 1.89.13–60 (parallel Mārkaṇḍeya 96–97) | `stotras/other/` |
| `HanumadDvadashanamaStotram.tex` | not traced; current in various sources | `stotras/hanuman/` |
| `SnanaKaleSmaraniyaMantrah.tex` | per-verse notes (Skanda, Devībhāgavata, Garuḍa) | `stotras/dhyanam/` or a shared snāna include |
| `agni-sahasranama/` | «अग्निसहस्रनामस्तोत्रम् अग्नि-अष्टोत्तरशतनामस्तोत्रं च», साम्बदीक्षित, Śrī Kāmakoṭi Kośasthānam, Madras, 1973 (published with the permission of Kāmakoṭi Prakāśanam) | stotras: a new `stotras/agni/`; Gaṇapati stava and aṣṭaka in `stotras/ganesha/` |
| `vishnu/ChaturvimshatiMurtiStotram.tex` | Agni Purāṇa 48, pp. 116-117 (the Vedic Literature Collection PDF, decoded by lipi-drishti) | `stotras/vishnu/` |
| `vishnu/PapapranashanaStotram.tex` | Agni Purāṇa 172, pp. 435-437 (the same; parallels in the Viṣṇu- and Garuḍa-purāṇas) | `stotras/vishnu/` |
| `vishnu/VishnuPanjaram.tex` | Agni Purāṇa 269, pp. 671-672 (the same) | `stotras/vishnu/` |
| `shiva/VasishthaKrtaLingaStotram.tex` | Agni Purāṇa 217, pp. 515-516 (the same) | `stotras/shiva/` |

`agni-sahasranama/` also holds:
- `transcription/`: the page-by-page transcription of the scans, which is the reference for proofreading.
- `agni-sahasranama-index.tsv`: the booklet's alphabetical index (name, śloka, Ṛgveda reference).
- `index_vs_1000_mismatches.txt`: index entries checked against the nāmāvali (in
  namavali-manjari `drafts/Agni_1000.tex`). The mismatches are proofreading leads.

`house-rules.tex` sets two drafts (short and full) of the house rules for the colophons of the two books; Karthik is to choose.

## Stotras by deity

The Stotraratnāvalī texts come from the proofread Gita Press text (lipi-drishti, branch `gitapress-text`),
with house spelling (class nasals, avagraha, consonant-final words apart) and refrains written out in full.
Page numbers are the printed ones. `Rudrashtakam.tex` keeps the print's spelling throughout, as Tulasīdāsa's.
The last column counts the open `% ?` doubts.

| File | Stotra | Source | `% ?` |
|---|---|---|---|
| `dhyanam/BhagavataPratahSmaranam.tex` | भागवतप्रातःस्मरणम् | Stotraratnāvalī (Gita Press), pp. 257-258 |  |
| `ganesha/GaneshaPratahSmaranaStotram.tex` | गणेशप्रातःस्मरणस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 255-256 |  |
| `ganesha/SankatanashanaGaneshaStotram.tex` | सङ्कटनाशनगणेशस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 219-220 |  |
| `vishnu/VishnuPratahSmaranaStotram.tex` | विष्णुप्रातःस्मरणस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 249-250 |  |
| `vishnu/ChatuhshlokiBhagavatam.tex` | चतुःश्लोकी भागवतम् | Stotraratnāvalī (Gita Press), pp. 282-283 |  |
| `vishnu/Narayanashtakam.tex` | श्रीनारायणाष्टकम् | Stotraratnāvalī (Gita Press), pp. 82-84 |  |
| `vishnu/NyasaDashakam.tex` | न्यासदशकम् | Stotraratnāvalī (Gita Press), pp. 15-17 |  |
| `vishnu/Shatpadi.tex` | षट्पदीस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 12-13 |  |
| `vishnu/VishnuAshtavimshatiNamaStotram.tex` | श्रीविष्णोरष्टाविंशतिनामस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 10-11 | 1 |
| `krishna/GajendraMoksha.tex` | गजेन्द्रमोक्षः | Bhāgavatam 8.3 |  |
| `krishna/GovindaDamodaraStotram.tex` | गोविन्ददामोदरस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 189-203 | 1 |
| `krishna/KuntiStuti.tex` | कुन्तीस्तुतिः | Bhāgavatam 1.8.18–43 |  |
| `krishna/MangalaGitam.tex` | मङ्गलगीतम् | Stotraratnāvalī (Gita Press), pp. 102-103 |  |
| `krishna/NandakumaraAshtakam.tex` | श्रीनन्दकुमाराष्टकम् | Stotraratnāvalī (Gita Press), pp. 210-212 |  |
| `rama/RamaPratahSmaranaStotram.tex` | रामप्रातःस्मरणस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 250-252 |  |
| `rama/RamaMangalashasanam.tex` | श्रीराममङ्गलाशासनम् | Stotraratnāvalī (Gita Press), pp. 158-160 | 2 |
| `shiva/DvadashaJyotirlingaStotram2.tex` | द्वादशज्योतिर्लिङ्गस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 37-40 |  |
| `shiva/PashupatyAshtakam.tex` | श्रीपशुपत्यष्टकम् | Stotraratnāvalī (Gita Press), pp. 48-50 | 1 |
| `shiva/Rudrashtakam.tex` | श्रीरुद्राष्टकम् | Stotraratnāvalī (Gita Press), pp. 46-48 |  |
| `shiva/ShivaTandavaStotram.tex` | शिवताण्डवस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 41-45 |  |
| `shiva/Shivashtakam.tex` | शिवाष्टकम् | Stotraratnāvalī (Gita Press), pp. 30-32 | 1 |
| `shiva/VedasaraShivaStava.tex` | वेदसारशिवस्तवः | Stotraratnāvalī (Gita Press), pp. 26-29 |  |
| `shakti/DeviPratahSmaranaStotram.tex` | देवीप्रातःस्मरणस्तोत्रम् | Stotraratnāvalī (Gita Press), p. 254 |  |
| `shakti/Anandalahari.tex` | आनन्दलहरी | Stotraratnāvalī (Gita Press), pp. 64-71 | 1 |
| `shakti/BhagavatiStotram.tex` | श्रीभगवतीस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 72-73 |  |
| `shakti/Bhavanyashtakam.tex` | भवान्यष्टकम् | Stotraratnāvalī (Gita Press), pp. 62-64 |  |
| `shakti/DevyaparadhaKshamapanaStotram.tex` | देव्यपराधक्षमापनस्तोत्रम् | Stotraratnāvalī (Gita Press), pp. 58-62 | 2 |
| `nadi/GangashtakamValmiki.tex` | गङ्गाष्टकम् | Stotraratnāvalī (Gita Press), pp. 232-235 |  |
| `nadi/YamunashtakamTotakam.tex` | यमुनाष्टकम् | Stotraratnāvalī (Gita Press), pp. 244-247 |  |
| `other/Dhanyashtakam.tex` | धन्याष्टकम् | Stotraratnāvalī (Gita Press), pp. 264-267 |  |
| `other/KaupinaPanchakam.tex` | कौपीनपञ्चकम् | Stotraratnāvalī (Gita Press), p. 268 |  |
| `other/Parapuja.tex` | परापूजा | Stotraratnāvalī (Gita Press), pp. 269-271 |  |
| `other/SadhanaPanchakam.tex` | साधनपञ्चकम् | Stotraratnāvalī (Gita Press), pp. 262-264 |  |

## The books of stutis: repositories of their own

Since 30 December 2026 the complete collections are kept apart, and `स्तोत्रमहोदधिः` has a selection from them:

- भागवतस्तोत्रसुधा: [bhagavata-stotra-sudha](https://github.com/stotrasamhita/bhagavata-stotra-sudha)
- महाभारतस्तोत्रसुधा: [mahabharata-stotra-sudha](https://github.com/stotrasamhita/mahabharata-stotra-sudha)
- अध्यात्मरामायणस्तोत्रसुधा: [adhyatma-ramayana-stotra-sudha](https://github.com/stotrasamhita/adhyatma-ramayana-stotra-sudha); the 17 of the mahodadhi are still in `stotras/adhyatma-ramayana-stotras/`, and the single PDFs of all of them in `stotras-pdf/` and its siblings

Those chosen for the mahodadhi are copied into `stotras/<deity>/` once proofread. The `shared.tsv` of each repository lists what is in both places, and its `check_shared.py` compares the two; correct a shared stotra in both.
