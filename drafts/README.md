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

## भागवतस्तोत्रसुधा: `bhagavatam/`

All the stutis of the Śrīmad Bhāgavatam, one folder for each skandha. The list starts from the 75 stutis of the Gita Press
भागवतस्तुतिसंग्रह; the other 23 were added from the Bhāgavatam itself. `bhagavatam/bhagavata-stotra-sudha.tex` is the book, in the order of the text:
`latexmk -xelatex drafts/bhagavatam/bhagavata-stotra-sudha.tex`, from the root.

The text is that of the Gita Press Bhāgavatam (lipi-drishti, branch `gitapress-text`), in house spelling. It was compared by script with the GRETIL text:
slips of the extraction were corrected against the printed page, and true variants were left as Gita Press has them. The `%` after a verse is its place in
the Bhāgavatam. Files outside `bhagavatam/` are used where they are, not copied.

| Bhāgavatam | Stuti | File | `% ?` |
|---|---|---|---|
| 1.8.18–43 | कुन्तीस्तुतिः | `krishna/KuntiStuti.tex` |  |
| 1.9.32–42 | भीष्मस्तुतिः | `../stotras/krishna/BhishmaStuti.tex` |  |
| 1.10.21–30 | इन्द्रप्रस्थपुरस्त्रीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-01/PuraStriStuti.tex` |  |
| 2.4.12–24 | शुककृत-मङ्गलाचरणम् | `bhagavatam/skandha-02/ShukakrtaMangalam.tex` |  |
| 2.9.30–36 | चतुःश्लोकी भागवतम् | `vishnu/ChatuhshlokiBhagavatam.tex` |  |
| 3.5.38–50 | तत्त्वदेवकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/TattvaDevaStuti.tex` |  |
| 3.9.1–25 | ब्रह्मकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/BrahmaStuti.tex` |  |
| 3.13.34–45 | ऋषिकृत-यज्ञवराहस्तुतिः | `bhagavatam/skandha-03/YajnaVarahaStuti.tex` |  |
| 3.15.46–50 | सनकादिकुमारकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/KumaraStuti.tex` |  |
| 3.21.13–21 | कर्दमकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/KardamaStuti.tex` |  |
| 3.24.27–34 | कर्दमकृत-कपिलस्तुतिः | `bhagavatam/skandha-03/KardamakrtaKapilaStuti.tex` |  |
| 3.31.12–21 | गर्भस्थजीवकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/GarbhasthaJivaStuti.tex` |  |
| 3.33.2–8 | देवहूतिकृत-कपिलस्तुतिः | `bhagavatam/skandha-03/DevahutiStuti.tex` |  |
| 4.7.26–47 | दक्षयज्ञे भगवत्स्तुतिः | `bhagavatam/skandha-04/DakshayajnaStuti.tex` |  |
| 4.9.6–17 | ध्रुवस्तुतिः | `../stotras/krishna/DhruvakrtaBhagavatStavam.tex` |  |
| 4.17.29–36 | पृथिवीकृत-पृथुस्तुतिः | `bhagavatam/skandha-04/PrithiviStuti.tex` |  |
| 4.20.23–31 | पृथुकृत-भगवत्स्तुतिः | `bhagavatam/skandha-04/PrithuStuti.tex` |  |
| 4.24.33–79 | रुद्रगीतम् | `bhagavatam/skandha-04/RudraGitam.tex` |  |
| 4.30.22–42 | प्रचेतःकृत-भगवत्स्तुतिः | `bhagavatam/skandha-04/PrachetasStuti.tex` |  |
| 5.3.4–15 | ऋत्विक्कृत-भगवत्स्तुतिः | `bhagavatam/skandha-05/RtvikStuti.tex` |  |
| 5.17.17–24 | भवकृत-सङ्कर्षणस्तुतिः | `bhagavatam/skandha-05/SankarshanaStuti.tex` |  |
| 5.18.2–6 | भद्रश्रवःकृत-हयशीर्षस्तुतिः | `bhagavatam/skandha-05/HayashirshaStuti.tex` |  |
| 5.18.8–14 | प्रह्लादकृत-नृसिंहस्तुतिः (हरिवर्षे) | `bhagavatam/skandha-05/PrahladakrtaNrisimhaStuti-Harivarsha.tex` |  |
| 5.18.18–23 | लक्ष्मीकृत-कामदेवस्तुतिः | `bhagavatam/skandha-05/LakshmikrtaKamadevaStuti.tex` |  |
| 5.18.25–28 | मनुकृत-मत्स्यस्तुतिः | `bhagavatam/skandha-05/ManukrtaMatsyaStuti.tex` |  |
| 5.18.30–33 | अर्यमकृत-कूर्मस्तुतिः | `bhagavatam/skandha-05/AryamakrtaKurmaStuti.tex` |  |
| 5.18.35–39 | भूमिकृत-वराहस्तुतिः | `bhagavatam/skandha-05/BhumikrtaVarahaStuti.tex` |  |
| 5.19.3–8 | हनूमत्कृत-श्रीरामस्तुतिः | `bhagavatam/skandha-05/HanumatkrtaRamaStuti.tex` |  |
| 5.19.11–15 | नारदकृत-नरनारायणस्तुतिः | `bhagavatam/skandha-05/NaradakrtaNaranarayanaStuti.tex` |  |
| 6.4.23–34 | हंसगुह्यस्तोत्रम् | `bhagavatam/skandha-06/HamsaguhyaStotram.tex` |  |
| 6.8.12–34 | नारायणकवचम् | `bhagavatam/skandha-06/NarayanaKavacham.tex` |  |
| 6.9.21–45 | देवकृत-नारायणस्तुतिः | `bhagavatam/skandha-06/DevakrtaNarayanaStuti.tex` |  |
| 6.11.24–27 | वृत्रकृत-भगवत्स्तुतिः | `bhagavatam/skandha-06/VrtraStuti.tex` |  |
| 6.16.18–25 | नारदोपदिष्टा सङ्कर्षणविद्या | `bhagavatam/skandha-06/SankarshanaVidya.tex` |  |
| 6.16.34–48 | चित्रकेतुकृत-सङ्कर्षणस्तुतिः | `bhagavatam/skandha-06/ChitraketuStuti.tex` |  |
| 7.3.26–38 | हिरण्यकशिपुकृत-ब्रह्मस्तुतिः | `bhagavatam/skandha-07/HiranyakashipukrtaBrahmaStuti.tex` |  |
| 7.8.40–56 | देवादिकृत-नृसिंहस्तुतिः | `bhagavatam/skandha-07/DevakrtaNrisimhaStuti.tex` |  |
| 7.9.8–50 | प्रह्लादकृत-नृसिंहस्तुतिः | `bhagavatam/skandha-07/PrahladaStuti.tex` |  |
| 7.10.2–10 | प्रह्लादप्रार्थना | `bhagavatam/skandha-07/PrahladaPrarthana.tex` |  |
| 8.1.9–16 | स्वायम्भुवमनुकृत-भगवत्स्तुतिः | `bhagavatam/skandha-08/SvayambhuvaManuStuti.tex` |  |
| 8.3.2–29 | गजेन्द्रमोक्षः | `krishna/GajendraMoksha.tex` |  |
| 8.5.26–50 | ब्रह्मकृत-अजितस्तुतिः | `bhagavatam/skandha-08/BrahmakrtaAjitaStuti.tex` |  |
| 8.6.8–15 | ब्रह्मकृत-भगवत्स्तुतिः (समुद्रमथने) | `bhagavatam/skandha-08/BrahmakrtaBhagavatStuti.tex` |  |
| 8.7.21–35 | प्रजापतिकृत-शिवस्तुतिः | `bhagavatam/skandha-08/PrajapatikrtaShivaStuti.tex` |  |
| 8.12.4–13 | शिवकृत-भगवत्स्तुतिः | `bhagavatam/skandha-08/ShivakrtaBhagavatStuti.tex` |  |
| 8.17.8–10 | अदितिकृत-भगवत्स्तुतिः | `bhagavatam/skandha-08/AditiStuti.tex` | 1 |
| 8.17.25–28 | ब्रह्मकृत-वामनस्तुतिः | `bhagavatam/skandha-08/BrahmakrtaVamanaStuti.tex` |  |
| 8.22.2–11 | बलिकृत-वामनस्तुतिः | `bhagavatam/skandha-08/BaliStuti.tex` |  |
| 8.22.20–20 | विन्ध्यावलिकृत-वामनस्तुतिः | `bhagavatam/skandha-08/VindhyavaliStuti.tex` |  |
| 8.22.21–23 | ब्रह्मकृत-वामनप्रार्थना | `bhagavatam/skandha-08/BrahmaPrarthana-BaliMoksha.tex` |  |
| 8.23.6–8 | प्रह्लादकृत-वामनस्तुतिः | `bhagavatam/skandha-08/PrahladakrtaVamanaStuti.tex` |  |
| 8.24.46–53 | सत्यव्रतकृत-मत्स्यस्तुतिः | `bhagavatam/skandha-08/SatyavrataStuti.tex` |  |
| 9.5.3–11 | अम्बरीषकृत-सुदर्शनस्तुतिः | `bhagavatam/skandha-09/SudarshanaStuti.tex` |  |
| 9.8.22–27 | अंशुमत्कृत-कपिलस्तुतिः | `bhagavatam/skandha-09/AmshumatkrtaKapilaStuti.tex` |  |
| 9.11.6–7 | ब्राह्मणकृत-श्रीरामस्तुतिः | `bhagavatam/skandha-09/BrahmanakrtaRamaStuti.tex` |  |
| 10.2.26–41 | देवकृत-गर्भस्तुतिः | `bhagavatam/skandha-10/GarbhaStuti.tex` |  |
| 10.3.13–22 | वसुदेवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/VasudevaStuti.tex` |  |
| 10.3.24–31 | देवकीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/DevakiStuti.tex` |  |
| 10.6.22–29 | बालरक्षा | `../stotras/krishna/Balaraksha.tex` |  |
| 10.10.29–38 | नलकूबरमणिग्रीवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NalakubaraManigrivaStuti.tex` |  |
| 10.14.1–40 | ब्रह्मकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/BrahmakrtaKrishnaStuti.tex` |  |
| 10.16.33–53 | नागपत्नीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NagapatniStuti.tex` | 1 |
| 10.16.56–59 | कालियकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/KaliyaStuti.tex` |  |
| 10.21.7–19 | वेणुगीतम् | `bhagavatam/skandha-10/VenuGitam.tex` | 1 |
| 10.23.38–51 | यज्वब्राह्मणानुतापः | `bhagavatam/skandha-10/YajvaBrahmanaStuti.tex` |  |
| 10.27.4–13 | इन्द्रकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/IndraStuti.tex` |  |
| 10.27.19–21 | सुरभिकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/SurabhiStuti.tex` |  |
| 10.28.5–8 | वरुणकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/VarunaStuti.tex` |  |
| 10.29.31–41 | प्रणयगीतम् | `bhagavatam/skandha-10/PranayaGitam.tex` |  |
| 10.31.1–19 | गोपीगीतम् | `bhagavatam/skandha-10/GopiGitam.tex` |  |
| 10.35.2–25 | युगलगीतम् | `bhagavatam/skandha-10/YugalaGitam.tex` |  |
| 10.37.11–24 | नारदकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NaradakrtaKrishnaStuti.tex` |  |
| 10.39.19–30 | गोपीविलापः | `bhagavatam/skandha-10/GopiVilapah.tex` |  |
| 10.40.1–30 | अक्रूरस्तुतिः | `bhagavatam/skandha-10/AkruraStuti.tex` |  |
| 10.47.12–21 | भ्रमरगीतम् | `bhagavatam/skandha-10/BhramaraGitam.tex` |  |
| 10.47.58–63 | उद्धवकृत-गोपीस्तुतिः | `bhagavatam/skandha-10/UddhavakrtaGopiStuti.tex` |  |
| 10.48.17–27 | अक्रूरकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/AkrurakrtaRamaKrishnaStuti.tex` |  |
| 10.51.46–58 | मुचुकुन्दस्तुतिः | `bhagavatam/skandha-10/MuchukundaStuti.tex` |  |
| 10.52.37–43 | रुक्मिणीसन्देशः | `bhagavatam/skandha-10/RukminiSandesha.tex` |  |
| 10.56.26–28 | जाम्बवत्कृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/JambavatkrtaKrishnaStuti.tex` |  |
| 10.59.25–31 | भूमिकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/BhumikrtaKrishnaStuti.tex` |  |
| 10.60.34–46 | रुक्मिणीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/RukminiStuti.tex` |  |
| 10.63.25–28 | माहेश्वरज्वरकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/JvaraStuti.tex` |  |
| 10.63.34–45 | रुद्रकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/RudrakrtaKrishnaStuti.tex` |  |
| 10.64.26–29 | नृगकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NrigaStuti.tex` |  |
| 10.68.44–48 | कौरवकृत-बलरामस्तुतिः | `bhagavatam/skandha-10/KauravakrtaBalaramaStuti.tex` |  |
| 10.70.25–30 | बद्धराजसन्देशः | `bhagavatam/skandha-10/BaddharajaSandesha.tex` |  |
| 10.73.8–16 | मुक्तराजकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/MuktarajaStuti.tex` |  |
| 10.84.16–26 | मुनिकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/MunikrtaKrishnaStuti.tex` |  |
| 10.85.3–20 | वसुदेवकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/VasudevakrtaRamaKrishnaStuti.tex` |  |
| 10.85.39–46 | बलिकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/BalikrtaRamaKrishnaStuti.tex` |  |
| 10.86.44–49 | श्रुतदेवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/ShrutadevaStuti.tex` |  |
| 10.87.14–41 | वेदस्तुतिः | `bhagavatam/skandha-10/VedaStuti.tex` |  |
| 10.90.15–24 | महिषीगीतम् | `bhagavatam/skandha-10/MahishiGitam.tex` | 1 |
| 11.5.33–34 | करभाजनोक्ता महापुरुषवन्दना | `bhagavatam/skandha-11/DhyeyamSada.tex` |  |
| 11.6.7–19 | देवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-11/DevakrtaKrishnaStuti.tex` |  |
| 12.6.67–72 | याज्ञवल्क्यकृत-सूर्यस्तुतिः | `bhagavatam/skandha-12/YajnavalkyakrtaSuryaStuti.tex` |  |
| 12.8.40–49 | मार्कण्डेयकृत-नरनारायणस्तुतिः | `bhagavatam/skandha-12/MarkandeyaStuti.tex` |  |
