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
भागवतस्तुतिसंग्रह; 23 more were added from the Bhāgavatam itself. Another 56 came from a second pass over the whole text
(December 2026): the short prayers, the opening and closing maṅgalas, the dhyānas and the gītās. `bhagavatam/bhagavata-stotra-sudha.tex` is the book, in the order of the text:
`latexmk -xelatex drafts/bhagavatam/bhagavata-stotra-sudha.tex`, from the root.

The text is that of the Gita Press Bhāgavatam (lipi-drishti, branch `gitapress-text`), in house spelling. It was compared by script with the GRETIL text:
slips of the extraction were corrected against the printed page, and true variants were left as Gita Press has them. The `%` after a verse is its place in
the Bhāgavatam. Files outside `bhagavatam/` are used where they are, not copied.

| Bhāgavatam | Stuti | File | `% ?` |
|---|---|---|---|
| 1.1.1–3, 1.2.2–4 | श्रीमद्भागवत-मङ्गलाचरणम् | `bhagavatam/skandha-01/BhagavataMangalacharanam.tex` |  |
| 1.7.22–25 | अर्जुनकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-01/ArjunakrtaKrishnaStuti.tex` |  |
| 1.8.9–10 | उत्तराकृत-श्रीकृष्णप्रार्थना | `bhagavatam/skandha-01/UttaraPrarthana.tex` |  |
| 1.8.18–43 | कुन्तीस्तुतिः | `krishna/KuntiStuti.tex` |  |
| 1.9.32–42 | भीष्मस्तुतिः | `../stotras/krishna/BhishmaStuti.tex` |  |
| 1.10.21–30 | इन्द्रप्रस्थपुरस्त्रीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-01/PuraStriStuti.tex` |  |
| 1.11.6–9 | द्वारकावासिकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-01/DvarakavasiStuti.tex` |  |
| 2.4.12–24 | शुककृत-मङ्गलाचरणम् | `bhagavatam/skandha-02/ShukakrtaMangalam.tex` |  |
| 2.9.30–36 | चतुःश्लोकी भागवतम् | `vishnu/ChatuhshlokiBhagavatam.tex` |  |
| 3.4.15–18 | उद्धवकृत-श्रीकृष्णप्रार्थना | `bhagavatam/skandha-03/UddhavaPrarthana.tex` |  |
| 3.5.38–50 | तत्त्वदेवकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/TattvaDevaStuti.tex` |  |
| 3.9.1–25 | ब्रह्मकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/BrahmaStuti.tex` |  |
| 3.13.34–45 | ऋषिकृत-यज्ञवराहस्तुतिः | `bhagavatam/skandha-03/YajnaVarahaStuti.tex` |  |
| 3.15.4–9 | देवकृत-ब्रह्मस्तुतिः | `bhagavatam/skandha-03/DevakrtaBrahmaStuti.tex` |  |
| 3.15.46–50 | सनकादिकुमारकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/KumaraStuti.tex` |  |
| 3.16.16–25 | सनकादिकुमारकृत-वैकुण्ठनाथस्तुतिः | `bhagavatam/skandha-03/KumarakrtaVaikunthaStuti.tex` |  |
| 3.21.13–21 | कर्दमकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/KardamaStuti.tex` |  |
| 3.24.27–34 | कर्दमकृत-कपिलस्तुतिः | `bhagavatam/skandha-03/KardamakrtaKapilaStuti.tex` |  |
| 3.25.7–11 | देवहूतिकृत-कपिलप्रार्थना | `bhagavatam/skandha-03/DevahutiPrarthana.tex` |  |
| 3.31.12–21 | गर्भस्थजीवकृत-भगवत्स्तुतिः | `bhagavatam/skandha-03/GarbhasthaJivaStuti.tex` |  |
| 3.33.2–8 | देवहूतिकृत-कपिलस्तुतिः | `bhagavatam/skandha-03/DevahutiStuti.tex` |  |
| 4.1.56–57 | देवकृत-नरनारायणस्तुतिः | `bhagavatam/skandha-04/DevakrtaNaranarayanaStuti.tex` |  |
| 4.4.11–16 | सतीकृत-शिवमहिमस्तुतिः | `bhagavatam/skandha-04/SatikrtaShivaMahima.tex` |  |
| 4.6.42–53 | ब्रह्मकृत-रुद्रस्तुतिः | `bhagavatam/skandha-04/BrahmakrtaRudraStuti.tex` |  |
| 4.7.13–15 | दक्षकृत-शिवस्तुतिः | `bhagavatam/skandha-04/DakshakrtaShivaStuti.tex` |  |
| 4.7.26–47 | दक्षयज्ञे भगवत्स्तुतिः | `bhagavatam/skandha-04/DakshayajnaStuti.tex` |  |
| 4.9.6–17 | ध्रुवस्तुतिः | `../stotras/krishna/DhruvakrtaBhagavatStavam.tex` |  |
| 4.17.29–36 | पृथिवीकृत-पृथुस्तुतिः | `bhagavatam/skandha-04/PrithiviStuti.tex` |  |
| 4.20.23–31 | पृथुकृत-भगवत्स्तुतिः | `bhagavatam/skandha-04/PrithuStuti.tex` |  |
| 4.24.33–79 | रुद्रगीतम् | `bhagavatam/skandha-04/RudraGitam.tex` |  |
| 4.30.22–42 | प्रचेतःकृत-भगवत्स्तुतिः | `bhagavatam/skandha-04/PrachetasStuti.tex` |  |
| 5.3.4–15 | ऋत्विक्कृत-भगवत्स्तुतिः | `bhagavatam/skandha-05/RtvikStuti.tex` |  |
| 5.12.1–2, 5.13.21–23 | रहूगणकृत-जडभरतस्तुतिः | `bhagavatam/skandha-05/RahuganaStuti.tex` |  |
| 5.17.17–24 | भवकृत-सङ्कर्षणस्तुतिः | `bhagavatam/skandha-05/SankarshanaStuti.tex` |  |
| 5.18.2–6 | भद्रश्रवःकृत-हयशीर्षस्तुतिः | `bhagavatam/skandha-05/HayashirshaStuti.tex` |  |
| 5.18.8–14 | प्रह्लादकृत-नृसिंहस्तुतिः (हरिवर्षे) | `bhagavatam/skandha-05/PrahladakrtaNrisimhaStuti-Harivarsha.tex` |  |
| 5.18.18–23 | लक्ष्मीकृत-कामदेवस्तुतिः | `bhagavatam/skandha-05/LakshmikrtaKamadevaStuti.tex` |  |
| 5.18.25–28 | मनुकृत-मत्स्यस्तुतिः | `bhagavatam/skandha-05/ManukrtaMatsyaStuti.tex` |  |
| 5.18.30–33 | अर्यमकृत-कूर्मस्तुतिः | `bhagavatam/skandha-05/AryamakrtaKurmaStuti.tex` |  |
| 5.18.35–39 | भूमिकृत-वराहस्तुतिः | `bhagavatam/skandha-05/BhumikrtaVarahaStuti.tex` |  |
| 5.19.3–8 | हनूमत्कृत-श्रीरामस्तुतिः | `bhagavatam/skandha-05/HanumatkrtaRamaStuti.tex` |  |
| 5.19.11–15 | नारदकृत-नरनारायणस्तुतिः | `bhagavatam/skandha-05/NaradakrtaNaranarayanaStuti.tex` |  |
| 5.19.21–28 | देवकृत-भारतवर्षस्तुतिः | `bhagavatam/skandha-05/DevakrtaBharataStuti.tex` |  |
| 5.20.5, 5.20.12, 5.20.17, 5.20.23, 5.20.28, 5.20.33 | षड्द्वीपवासिमन्त्राः | `bhagavatam/skandha-05/DvipaMantrah.tex` |  |
| 5.23.4–9 | शिशुमारसंस्थान-भगवदुपस्थानम् | `bhagavatam/skandha-05/ShishumaraStuti.tex` |  |
| 5.25.9–13 | नारदकृत-अनन्तस्तुतिः | `bhagavatam/skandha-05/NaradakrtaAnantaStuti.tex` |  |
| 6.4.23–34 | हंसगुह्यस्तोत्रम् | `bhagavatam/skandha-06/HamsaguhyaStotram.tex` |  |
| 6.8.12–34 | नारायणकवचम् | `bhagavatam/skandha-06/NarayanaKavacham.tex` |  |
| 6.9.21–45 | देवकृत-नारायणस्तुतिः | `bhagavatam/skandha-06/DevakrtaNarayanaStuti.tex` |  |
| 6.11.24–27 | वृत्रकृत-भगवत्स्तुतिः | `bhagavatam/skandha-06/VrtraStuti.tex` |  |
| 6.16.18–25 | नारदोपदिष्टा सङ्कर्षणविद्या | `bhagavatam/skandha-06/SankarshanaVidya.tex` |  |
| 6.16.34–48 | चित्रकेतुकृत-सङ्कर्षणस्तुतिः | `bhagavatam/skandha-06/ChitraketuStuti.tex` |  |
| 6.19.4–8, 6.19.11–14 | पुंसवनव्रते लक्ष्मीनारायणस्तोत्रम् | `bhagavatam/skandha-06/LakshmiNarayanaStotram-PumsavanaVratam.tex` |  |
| 7.3.26–38 | हिरण्यकशिपुकृत-ब्रह्मस्तुतिः | `bhagavatam/skandha-07/HiranyakashipukrtaBrahmaStuti.tex` |  |
| 7.5.23–24 | नवलक्षणा भक्तिः | `bhagavatam/skandha-07/NavalakshanaBhakti.tex` |  |
| 7.8.40–56 | देवादिकृत-नृसिंहस्तुतिः | `bhagavatam/skandha-07/DevakrtaNrisimhaStuti.tex` |  |
| 7.9.8–50 | प्रह्लादकृत-नृसिंहस्तुतिः | `bhagavatam/skandha-07/PrahladaStuti.tex` |  |
| 7.10.2–10 | प्रह्लादप्रार्थना | `bhagavatam/skandha-07/PrahladaPrarthana.tex` |  |
| 7.10.26–29 | ब्रह्मकृत-नृसिंहस्तुतिः | `bhagavatam/skandha-07/BrahmakrtaNrisimhaStuti.tex` |  |
| 8.1.9–16 | स्वायम्भुवमनुकृत-भगवत्स्तुतिः | `bhagavatam/skandha-08/SvayambhuvaManuStuti.tex` |  |
| 8.3.2–29 | गजेन्द्रमोक्षः | `krishna/GajendraMoksha.tex` |  |
| 8.4.17–25 | गजेन्द्रमोक्षे प्रातःस्मरणम् | `bhagavatam/skandha-08/GajendraMokshaPratahSmaranam.tex` |  |
| 8.5.26–50 | ब्रह्मकृत-अजितस्तुतिः | `bhagavatam/skandha-08/BrahmakrtaAjitaStuti.tex` |  |
| 8.6.8–15 | ब्रह्मकृत-भगवत्स्तुतिः (समुद्रमथने) | `bhagavatam/skandha-08/BrahmakrtaBhagavatStuti.tex` |  |
| 8.7.21–35 | प्रजापतिकृत-शिवस्तुतिः | `bhagavatam/skandha-08/PrajapatikrtaShivaStuti.tex` |  |
| 8.12.4–13 | शिवकृत-भगवत्स्तुतिः | `bhagavatam/skandha-08/ShivakrtaBhagavatStuti.tex` |  |
| 8.16.29–37 | पयोव्रतस्तोत्रम् | `bhagavatam/skandha-08/PayovrataStotram.tex` |  |
| 8.17.8–10 | अदितिकृत-भगवत्स्तुतिः | `bhagavatam/skandha-08/AditiStuti.tex` | 1 |
| 8.17.25–28 | ब्रह्मकृत-वामनस्तुतिः | `bhagavatam/skandha-08/BrahmakrtaVamanaStuti.tex` |  |
| 8.18.29–31 | बलिकृतं वामनस्वागतम् | `bhagavatam/skandha-08/BalikrtaVamanaSvagatam.tex` |  |
| 8.22.2–11 | बलिकृत-वामनस्तुतिः | `bhagavatam/skandha-08/BaliStuti.tex` |  |
| 8.22.20–20 | विन्ध्यावलिकृत-वामनस्तुतिः | `bhagavatam/skandha-08/VindhyavaliStuti.tex` |  |
| 8.22.21–23 | ब्रह्मकृत-वामनप्रार्थना | `bhagavatam/skandha-08/BrahmaPrarthana-BaliMoksha.tex` |  |
| 8.23.6–8 | प्रह्लादकृत-वामनस्तुतिः | `bhagavatam/skandha-08/PrahladakrtaVamanaStuti.tex` |  |
| 8.24.25–30 | सत्यव्रतकृत-मत्स्यस्तुतिः | `bhagavatam/skandha-08/SatyavratakrtaMatsyaStuti.tex` |  |
| 8.24.46–53 | सत्यव्रतकृत-मत्स्यस्तुतिः | `bhagavatam/skandha-08/SatyavrataStuti.tex` |  |
| 9.5.3–11 | अम्बरीषकृत-सुदर्शनस्तुतिः | `bhagavatam/skandha-09/SudarshanaStuti.tex` |  |
| 9.8.22–27 | अंशुमत्कृत-कपिलस्तुतिः | `bhagavatam/skandha-09/AmshumatkrtaKapilaStuti.tex` |  |
| 9.11.6–7 | ब्राह्मणकृत-श्रीरामस्तुतिः | `bhagavatam/skandha-09/BrahmanakrtaRamaStuti.tex` |  |
| 10.2.11–12 | दुर्गानामानि | `bhagavatam/skandha-10/DurgaNamani.tex` |  |
| 10.2.26–41 | देवकृत-गर्भस्तुतिः | `bhagavatam/skandha-10/GarbhaStuti.tex` |  |
| 10.3.13–22 | वसुदेवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/VasudevaStuti.tex` |  |
| 10.3.24–31 | देवकीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/DevakiStuti.tex` |  |
| 10.6.22–29 | बालरक्षा | `../stotras/krishna/Balaraksha.tex` |  |
| 10.10.29–38 | नलकूबरमणिग्रीवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NalakubaraManigrivaStuti.tex` |  |
| 10.14.1–40 | ब्रह्मकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/BrahmakrtaKrishnaStuti.tex` |  |
| 10.16.33–53 | नागपत्नीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NagapatniStuti.tex` | 1 |
| 10.16.56–59 | कालियकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/KaliyaStuti.tex` |  |
| 10.21.5 | वेणुगोपालध्यानम् | `bhagavatam/skandha-10/BarhapidamDhyanam.tex` |  |
| 10.21.7–19 | वेणुगीतम् | `bhagavatam/skandha-10/VenuGitam.tex` | 1 |
| 10.22.4 | गोपीकृत-कात्यायनीमन्त्रः | `bhagavatam/skandha-10/KatyayaniMantra.tex` |  |
| 10.23.38–51 | यज्वब्राह्मणानुतापः | `bhagavatam/skandha-10/YajvaBrahmanaStuti.tex` |  |
| 10.27.4–13 | इन्द्रकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/IndraStuti.tex` |  |
| 10.27.19–21 | सुरभिकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/SurabhiStuti.tex` |  |
| 10.28.5–8 | वरुणकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/VarunaStuti.tex` |  |
| 10.29.31–41 | प्रणयगीतम् | `bhagavatam/skandha-10/PranayaGitam.tex` |  |
| 10.31.1–19 | गोपीगीतम् | `bhagavatam/skandha-10/GopiGitam.tex` |  |
| 10.34.15–17 | सुदर्शनकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/SudarshanakrtaKrishnaStuti.tex` |  |
| 10.35.2–25 | युगलगीतम् | `bhagavatam/skandha-10/YugalaGitam.tex` |  |
| 10.37.11–24 | नारदकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NaradakrtaKrishnaStuti.tex` |  |
| 10.39.19–30 | गोपीविलापः | `bhagavatam/skandha-10/GopiVilapah.tex` |  |
| 10.40.1–30 | अक्रूरस्तुतिः | `bhagavatam/skandha-10/AkruraStuti.tex` |  |
| 10.41.11–16 | अक्रूरकृत-श्रीकृष्णप्रार्थना | `bhagavatam/skandha-10/AkruraPrarthana.tex` |  |
| 10.41.45–48 | सुदामकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/SudamakrtaRamaKrishnaStuti.tex` |  |
| 10.44.13–16 | मथुरापुरस्त्रीगीतम् | `bhagavatam/skandha-10/MathuraStriGitam.tex` |  |
| 10.47.12–21 | भ्रमरगीतम् | `bhagavatam/skandha-10/BhramaraGitam.tex` |  |
| 10.47.58–63 | उद्धवकृत-गोपीस्तुतिः | `bhagavatam/skandha-10/UddhavakrtaGopiStuti.tex` |  |
| 10.48.17–27 | अक्रूरकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/AkrurakrtaRamaKrishnaStuti.tex` |  |
| 10.49.11–13 | कुन्तीकृत-श्रीकृष्णप्रार्थना | `bhagavatam/skandha-10/KuntiPrarthana.tex` |  |
| 10.51.46–58 | मुचुकुन्दस्तुतिः | `bhagavatam/skandha-10/MuchukundaStuti.tex` |  |
| 10.52.37–43 | रुक्मिणीसन्देशः | `bhagavatam/skandha-10/RukminiSandesha.tex` |  |
| 10.53.46 | रुक्मिणीकृत-अम्बिकाप्रार्थना | `bhagavatam/skandha-10/RukminikrtaAmbikaPrarthana.tex` |  |
| 10.56.26–28 | जाम्बवत्कृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/JambavatkrtaKrishnaStuti.tex` |  |
| 10.59.25–31 | भूमिकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/BhumikrtaKrishnaStuti.tex` |  |
| 10.60.34–46 | रुक्मिणीकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/RukminiStuti.tex` |  |
| 10.63.25–28 | माहेश्वरज्वरकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/JvaraStuti.tex` |  |
| 10.63.34–45 | रुद्रकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/RudrakrtaKrishnaStuti.tex` |  |
| 10.64.26–29 | नृगकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/NrigaStuti.tex` |  |
| 10.65.26–27 | यमुनाकृत-बलरामस्तुतिः | `bhagavatam/skandha-10/YamunakrtaBalaramaStuti.tex` |  |
| 10.68.44–48 | कौरवकृत-बलरामस्तुतिः | `bhagavatam/skandha-10/KauravakrtaBalaramaStuti.tex` |  |
| 10.70.25–30 | बद्धराजसन्देशः | `bhagavatam/skandha-10/BaddharajaSandesha.tex` |  |
| 10.70.37–39 | नारदकृत-श्रीकृष्णस्तुतिः (सुधर्मायाम्) | `bhagavatam/skandha-10/NaradakrtaKrishnaStuti-Sudharma.tex` |  |
| 10.73.8–16 | मुक्तराजकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/MuktarajaStuti.tex` |  |
| 10.84.16–26 | मुनिकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/MunikrtaKrishnaStuti.tex` |  |
| 10.85.3–20 | वसुदेवकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/VasudevakrtaRamaKrishnaStuti.tex` |  |
| 10.85.29–33 | देवकीकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/DevakikrtaRamaKrishnaStuti.tex` |  |
| 10.85.39–46 | बलिकृत-रामकृष्णस्तुतिः | `bhagavatam/skandha-10/BalikrtaRamaKrishnaStuti.tex` |  |
| 10.86.31–36 | बहुलाश्वकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/BahulashvakrtaKrishnaStuti.tex` |  |
| 10.86.44–49 | श्रुतदेवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-10/ShrutadevaStuti.tex` |  |
| 10.87.14–41 | वेदस्तुतिः | `bhagavatam/skandha-10/VedaStuti.tex` |  |
| 10.90.15–24 | महिषीगीतम् | `bhagavatam/skandha-10/MahishiGitam.tex` | 1 |
| 10.90.48 | जयति जननिवासः | `bhagavatam/skandha-10/JayatiJananivasah.tex` | 1 |
| 11.5.29–30 | द्वापरयुगे भगवन्नमस्कारः | `bhagavatam/skandha-11/DvaparaNamaskara.tex` |  |
| 11.5.33–34 | करभाजनोक्ता महापुरुषवन्दना | `bhagavatam/skandha-11/DhyeyamSada.tex` |  |
| 11.6.7–19 | देवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-11/DevakrtaKrishnaStuti.tex` |  |
| 11.6.42–49 | उद्धवकृत-श्रीकृष्णस्तुतिः | `bhagavatam/skandha-11/UddhavakrtaKrishnaStuti.tex` |  |
| 11.7.14–18 | उद्धवकृत-शरणागतिः | `bhagavatam/skandha-11/UddhavaSharanagati.tex` | 1 |
| 11.29.37–40 | उद्धवकृत-श्रीकृष्णस्तुतिः (बदरीप्रस्थाने) | `bhagavatam/skandha-11/UddhavakrtaKrishnaStuti-Badari.tex` |  |
| 12.6.2–7 | परीक्षित्कृत-शुकस्तुतिः | `bhagavatam/skandha-12/ParikshitkrtaShukaStuti.tex` |  |
| 12.6.67–72 | याज्ञवल्क्यकृत-सूर्यस्तुतिः | `bhagavatam/skandha-12/YajnavalkyakrtaSuryaStuti.tex` |  |
| 12.8.40–49 | मार्कण्डेयकृत-नरनारायणस्तुतिः | `bhagavatam/skandha-12/MarkandeyaStuti.tex` | 1 |
| 12.9.4–6 | मार्कण्डेयकृत-नरनारायणप्रार्थना | `bhagavatam/skandha-12/MarkandeyaPrarthana.tex` |  |
| 12.10.28–34 | मार्कण्डेयकृत-शिवस्तुतिः | `bhagavatam/skandha-12/MarkandeyakrtaShivaStuti.tex` |  |
| 12.12.66–68, 12.13.1, 12.13.19–23 | श्रीमद्भागवतोपसंहार-मङ्गलम् | `bhagavatam/skandha-12/BhagavataUpasamharaMangalam.tex` |  |

Appendices, after the twelfth skandha: ध्यानानि (six) and गीताः (four).

| Bhāgavatam | Stuti | File | `% ?` |
|---|---|---|---|
| 2.1.23–38 | विराट्पुरुषध्यानम् | `bhagavatam/skandha-02/ViratpurushaDhyanam.tex` |  |
| 2.2.8–13 | हृदयस्थपुरुषध्यानम् | `bhagavatam/skandha-02/HridayasthaPurushaDhyanam.tex` |  |
| 3.28.13–33 | कपिलोक्तं भगवद्ध्यानम् | `bhagavatam/skandha-03/KapiloktaBhagavadDhyanam.tex` |  |
| 4.6.33–39 | वटमूलस्थ-शिवध्यानम् | `bhagavatam/skandha-04/VatamulasthaShivaDhyanam.tex` |  |
| 4.8.45–51 | नारदोक्तं भगवद्ध्यानम् | `bhagavatam/skandha-04/NaradoktaBhagavadDhyanam.tex` |  |
| 11.14.36–46 | उद्धवायोपदिष्टं भगवद्ध्यानम् | `bhagavatam/skandha-11/UddhavayaBhagavadDhyanam.tex` |  |
| 11.8.30–42 | पिङ्गलागीतम् | `bhagavatam/skandha-11/PingalaGitam.tex` |  |
| 11.16.1–41 | श्रीकृष्णोक्त-विभूतियोगः | `bhagavatam/skandha-11/VibhutiYogah.tex` |  |
| 11.23.42–58 | भिक्षुगीतम् | `bhagavatam/skandha-11/BhikshuGitam.tex` |  |
| 11.26.7–24 | ऐलगीतम् | `bhagavatam/skandha-11/AilaGitam.tex` |  |

## महाभारतस्तोत्रसुधा: `mahabharatam/`

The stutis of the Mahābhārata, one folder for each parva. `mahabharatam/mahabharata-stotra-sudha.tex` is the book, in the order of the text:
`latexmk -xelatex drafts/mahabharatam/mahabharata-stotra-sudha.tex`, from the root.

The text is the Kumbhakoṇam edition (southern recension), from the e-text of SARIT in the repo `Mahabharatam`; it is itself not proofread outside
Virāṭaparva. The places below, and the `%` after each verse, are its adhyāyas and verses, not those of Gita Press. The marks of the edition for passages of
particular recensions (quotation marks, square brackets) are dropped. Every line was compared with the critical edition (GRETIL): plain misprints were
corrected, each with a line `% e-text: …` under the verse, and variants were left as they are, with `% ?` where the reading is in doubt.
Files outside `mahabharatam/` are used where they are, not copied.

| Mahābhārata | Stuti | File | `% ?` |
|---|---|---|---|
| 1.3.57–68 | उपमन्युकृत-अश्विनीस्तुतिः | `mahabharatam/parva-01/UpamanyuKrtaAshviniStuti.tex` | 1 |
| 1.3.134b–142 | उत्तङ्ककृत-नागस्तुतिः | `mahabharatam/parva-01/UttankaKrtaNagaStuti.tex` |  |
| 1.3.146–149 | उत्तङ्ककृत-इन्द्रस्तुतिः | `mahabharatam/parva-01/UttankaKrtaIndraStuti.tex` |  |
| 1.23.15b–26 | देवकृत-गरुडस्तुतिः | `mahabharatam/parva-01/DevaKrtaGarudaStuti.tex` |  |
| 1.25.7b–17 | कद्रूकृत-इन्द्रस्तुतिः | `mahabharatam/parva-01/KadruKrtaIndraStuti.tex` |  |
| 1.189.24–27 | वसिष्ठकृत-सूर्यस्तुतिः | `mahabharatam/parva-01/VasishthaKrtaSuryaStuti.tex` |  |
| 1.255.23b–31a | मन्दपालकृत-अग्निस्तुतिः | `mahabharatam/parva-01/MandapalaKrtaAgniStuti.tex` |  |
| 1.258.7–19 | शार्ङ्गककृत-अग्निस्तुतिः | `mahabharatam/parva-01/SharngakaKrtaAgniStuti.tex` | 1 |
| 2.32.43–52 | सहदेवकृत-अग्निस्तुतिः | `mahabharatam/parva-02/SahadevaKrtaAgniStuti.tex` |  |
| 2.90.43–47 | द्रौपदीकृत-कृष्णप्रार्थना | `mahabharatam/parva-02/DraupadiKrtaKrishnaPrarthana.tex` |  |
| 3.3.17–50 | युधिष्ठिरकृत-सूर्यस्तुतिः | `mahabharatam/parva-03/YudhishthiraKrtaSuryaStuti.tex` | 2 |
| 3.3 | सूर्याष्टोत्तरशतनामस्तोत्रम् | `../stotras/shatanama/SuryaAshtottaraShatanamaStotram.tex` |  |
| 3.12.11–44 | अर्जुनकृत-कृष्णस्तुतिः | `mahabharatam/parva-03/ArjunaKrtaKrishnaStuti.tex` |  |
| 3.12.52–62 | द्रौपदीकृत-कृष्णस्तुतिः | `mahabharatam/parva-03/DraupadiKrtaKrishnaStuti.tex` |  |
| 3.39.74–82 | अर्जुनकृत-शिवस्तुतिः | `mahabharatam/parva-03/ArjunaKrtaShivaStuti.tex` | 1 |
| 3.101.21–26; 3.102.1–5 | देवकृत-विष्णुस्तुतिः (कालेयवधे) | `mahabharatam/parva-03/DevaKrtaVishnuStuti-Kaleya.tex` |  |
| 3.204.14–23 | उदङ्ककृत-विष्णुस्तुतिः | `mahabharatam/parva-03/UdankaKrtaVishnuStuti.tex` |  |
| 3.233.3–9 | स्कन्दनामस्तोत्रम् | `mahabharatam/parva-03/SkandaNamaStotram.tex` | 1 |
| 3.233.10–21 | मार्कण्डेयकृत-स्कन्दस्तुतिः | `mahabharatam/parva-03/MarkandeyaKrtaSkandaStuti.tex` |  |
| 3.264.8–15 | द्रौपदीकृत-कृष्णस्तुतिः (दुर्वासआगमने) | `mahabharatam/parva-03/DraupadiKrtaKrishnaStuti-Durvasas.tex` |  |
| 4.8 | दुर्गास्तोत्रम् (युधिष्ठिरकृतम्) | `../stotras/shakti/YudhishthiraKrtaDurgaStotram.tex` |  |
| 5.10.6b–9 | देवकृत-विष्णुस्तुतिः (वृत्रवधे) | `mahabharatam/parva-05/DevaKrtaVishnuStuti-Vrtra.tex` |  |
| 5.16.1–8 | बृहस्पतिकृत-अग्निस्तुतिः | `mahabharatam/parva-05/BrihaspatiKrtaAgniStuti.tex` |  |
| 5.16.14–18a | बृहस्पतिकृत-इन्द्रस्तुतिः | `mahabharatam/parva-05/BrihaspatiKrtaIndraStuti.tex` |  |
| 6.23 | दुर्गास्तुतिः (अर्जुनकृता) | `../stotras/shakti/ArjunaKrtaDurgaStuti.tex` |  |
| 6.35 (Gītā 11.15–31, 36–46) | अर्जुनकृत-विश्वरूपस्तुतिः | `mahabharatam/parva-06/ArjunaKrtaVishvarupaStuti.tex` |  |
| 6.65.47–75 | ब्रह्मकृत-वासुदेवस्तुतिः | `mahabharatam/parva-06/BrahmaKrtaVasudevaStuti.tex` | 2 |
| 6.68.2–11 | ब्रह्मर्षिकृत-कृष्णस्तवः | `mahabharatam/parva-06/BrahmarshiKrtaKrishnaStavah.tex` |  |
| 7.80 | श्रीकृष्णार्जुनकृत-रुद्रस्तोत्रम् | `../stotras/shiva/RudraStotram.tex` |  |
| 7.202.76–83 | नारायणकृत-रुद्रस्तुतिः | `mahabharatam/parva-07/NarayanaKrtaRudraStuti.tex` | 2 |
| 7.203.9–18, 29–50, 148–152 | शतरुद्रीयम् (व्यासप्रोक्तम्) | `mahabharatam/parva-07/Shatarudriyam-Vyasa.tex` | 1 |
| 8.24.60–66 | देवकृत-शिवस्तुतिः (त्रिपुरवधे) | `mahabharatam/parva-08/DevaKrtaShivaStuti-Tripura.tex` | 1 |
| 9.43.30–32 | वसिष्ठकृत-सरस्वतीस्तुतिः | `mahabharatam/parva-09/VasishthaKrtaSarasvatiStuti.tex` |  |
| 10.7.2–12 | अश्वत्थामकृत-शिवस्तुतिः | `mahabharatam/parva-10/AshvatthamaKrtaShivaStuti.tex` | 1 |
| 12.42.2–16, 18 | युधिष्ठिरकृत-कृष्णनामस्तुतिः | `mahabharatam/parva-12/YudhishthiraKrtaKrishnaNamaStuti.tex` |  |
| 12.46 | भीष्मस्तवराजः | `../stotras/krishna/BhishmaStavaraja.tex` |  |
| 12.50.2–9 | भीष्मकृत-कृष्णस्तुतिः | `mahabharatam/parva-12/BhishmaKrtaKrishnaStuti.tex` |  |
| 12.210.10–87 | अनुस्मृतिस्तोत्रम् | `mahabharatam/parva-12/AnusmritiStotram.tex` |  |
| 12.290.74–185, 197–208 | दक्षकृत-शिवसहस्रनामस्तुतिः | `mahabharatam/parva-12/DakshaKrtaShivaSahasranamaStuti.tex` | 4 |
| 12.346.4 | नारदकृत-नारायणनामस्तोत्रम् (श्वेतद्वीपे) | `mahabharatam/parva-12/NaradaKrtaNarayanaNamaStotram.tex` | 1 |
| 12.357.38–45 | ब्रह्मकृत-हयग्रीवस्तुतिः | `mahabharatam/parva-12/BrahmaKrtaHayagrivaStuti.tex` |  |
| 13.42.33–53 | गरुडकृत-विष्णुस्तुतिः | `mahabharatam/parva-13/GarudaKrtaVishnuStuti.tex` | 1 |
| 13.45.275–318 | उपमन्युकृत-शिवस्तुतिः | `mahabharatam/parva-13/UpamanyuKrtaShivaStuti.tex` |  |
| 13.45.395–411 | कृष्णकृत-शिवस्तुतिः | `mahabharatam/parva-13/KrishnaKrtaShivaStuti.tex` |  |
| 13.47.12–65 | तण्डिकृत-शिवस्तुतिः | `mahabharatam/parva-13/TandiKrtaShivaStuti.tex` | 1 |
| 13.48 | शिवसहस्रनामस्तोत्रम् | `../stotras/big/ShivaSahasranamaStotram.tex` |  |
| 13.207.35–39 | मुनिकृत-शिवस्तुतिः | `mahabharatam/parva-13/MuniKrtaShivaStuti.tex` |  |
| 13.254 | विष्णुसहस्रनामस्तोत्रम् | `../stotras/big/VishnuSahasranamaStotram.tex` |  |
| 14.52.8–16 | अर्जुनकृत-कृष्णस्तुतिः (अनुगीतापर्वणि) | `mahabharatam/parva-14/ArjunaKrtaKrishnaStuti-Anugita.tex` |  |
| 14.55.7–14 | उदङ्ककृत-विश्वरूपस्तुतिः | `mahabharatam/parva-14/UdankaKrtaVishvarupaStuti.tex` |  |
| 14.114.37–44 | युधिष्ठिरकृत-कृष्णस्तुतिः | `mahabharatam/parva-14/YudhishthiraKrtaKrishnaStuti.tex` |  |
