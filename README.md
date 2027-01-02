# स्तोत्रसङ्ग्रहः (Stotra Sangrahah)

A collection of Sanskrit *stotras* — hymns of praise — typeset in Devanāgarī with LaTeX, compiled into a single book and also made available as smaller, themed booklets and individual PDFs.

This repository is the LaTeX source behind [stotrasamhita.github.io](https://stotrasamhita.github.io/) and the [StotraSamhita](https://github.com/StotraSamhita) project.

## What's here

The texts are organised at three levels:

- **Two books** — `स्तोत्रसङ्ग्रहः` (`shloka.tex`), the original handy collection, and `स्तोत्रमहोदधिः` (`stotramahodadhi.tex`), the large collection, by deity.
- **Themed compilations** — `compilations/`, smaller standalone booklets built around a festival, a practice, or a purpose (Navarātri, daily recitation, a children's primer, and so on).
- **Individual stotras** — `stotras/`, the underlying `.tex` source for each hymn, one file per stotra, organised by deity. These are the building blocks that both books and the compilations `\input{}`. Pre-built single-stotra PDFs (handy for sharing or printing just one hymn) live alongside in `stotras-pdf/`, `stotras-kindle-pdf/`, and `stotras-kindle-scribe-pdf/`, mirroring the same deity-wise folder structure.

Most stotra texts were originally sourced from [sanskritdocuments.org](http://sanskritdocuments.org/) and [prapatti.com](http://prapatti.com/), then corrected and typeset over several editions.

## The two books

| Book | Master file | List of stotras | What goes in |
|---|---|---|---|
| `स्तोत्रसङ्ग्रहः` (fourth edition) | `shloka.tex` | `stotras-sangrahah.tex` | A **closed list** of 157 stotras, based on the third edition (December 27, 2013) and in its order, with some later favourites; about 480 pages |
| `स्तोत्रमहोदधिः` | `stotramahodadhi.tex` | `stotras.tex` | The large collection, with a selection from the source books below |

**New stotras are added to `stotras.tex` only.** Do not add them to `stotras-sangrahah.tex`: that book is meant to stay small. Text corrections are made in the files under `stotras/`, and so reach both books.

Both books share `preamble.tex` and `frontmatter.tex`. The `stotramahodadhi*.tex` files (other than `-itihaasa`, which has its own title page and contents) define the title and preface (`\booktitle`, `\booksubtitle`, `\bookprefaces`) before they input `frontmatter.tex`; without those, it gives the `स्तोत्रसङ्ग्रहः` title and its four prefaces.

### The source books

The complete stutis of each source have repositories of their own; the mahodadhi takes a selection from them. See [`drafts/README.md`](drafts/README.md) for how shared stotras are kept in step.

- [भागवतस्तोत्रसुधा](https://github.com/stotrasamhita/bhagavata-stotra-sudha)
- [महाभारतस्तोत्रसुधा](https://github.com/stotrasamhita/mahabharata-stotra-sudha)
- [अध्यात्मरामायणस्तोत्रसुधा](https://github.com/stotrasamhita/adhyatma-ramayana-stotra-sudha)

### Format variants

Each book is built in several page-size variants, one `.tex`/`.pdf` pair each, since a layout that works on a phone screen doesn't work on a printed page. `स्तोत्रमहोदधिः` has print and Kindle variants under the same suffixes (`stotramahodadhi-print.tex`, `stotramahodadhi-kindle.tex`), but no 6×9. Its Kindle Scribe edition is `stotramahodadhi-itihaasa.tex`, in the ornate design of [stotra-utils](https://github.com/stotrasamhita/stotra-utils); keep that repository beside this one to build it. It takes its list from `stotras.tex`, like the other variants. The variants of `स्तोत्रसङ्ग्रहः`:

| Source | Output | Trim size | Notes |
|---|---|---|---|
| `shloka.tex` | [📄 `shloka.pdf`](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka.pdf) | 148×210 mm (A5-ish) | Default digital edition |
| `shloka-print.tex` | [📄 `shloka-print.pdf`](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-print.pdf) | 148×210 mm | Same size, with wider gutter margins for physical binding |
| `shloka-6x9.tex` | [📄 `shloka-6x9.pdf`](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-6x9.pdf) | 6×9 in | US trade paperback trim size (the PDF was last built in 2018) |
| `shloka-kindle.tex` | [📄 `shloka-kindle.pdf`](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-kindle.pdf) | 144×192 mm | Sized for Kindle paperback print-on-demand |
| `shloka-kindle-scribe.tex` | [📄 `shloka-kindle-scribe.pdf`](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-kindle-scribe.pdf) | 192×254 mm, 2 columns | Larger page for the Kindle Scribe's screen |

Each variant sets a couple of `etoolbox` booleans (`kindle`, `print`) and a page geometry, then defers everything else — headers, fonts, section styling — to the shared `preamble.tex`. The various `shloka-*coverpage*.pdf`/`.svg` files and `ShriRama.jpg` are cover art for the print/Kindle editions.

## Thematic compilations

`compilations/` holds smaller booklets, each built around a specific occasion or need rather than trying to be exhaustive. See [`compilations/README.md`](compilations/README.md) for what each one contains. Most follow the same per-variant pattern as the main book (a base edition plus `-print`, `-kindle`, `-kindle-scribe` siblings where relevant), and each folder is close to self-contained — it carries its own `preamble.tex`, `frontmatter.tex`, and a local copy of `shloka.sty`/`autocols.sty` rather than referencing the root or `latex-styles/` copies, so folders can be built independently and have occasionally drifted slightly from the root versions.

## Shared build assets

- **`latex-styles/`** — the canonical copies of the shared style packages (`shloka.sty`, `shloka-multilang.sty`, `stotrasamhita.sty`, `NerurA5.sty`) and a Grantha/Tamil reference table. See [`latex-styles/README.md`](latex-styles/README.md). Note that the root document and the `compilations/` booklets each keep their own local copy of `shloka.sty`/`autocols.sty` for build convenience, rather than pointing here directly.
- **`devata-images/`** — line drawings of eleven deities, one before the stotras of each in the books, and on title pages. `devata.sty` places them (`\devataplate{ganesha}`, `\devatatitle{krishna}`): charcoal on cream, or on white in the print and Kindle editions. The books use the small copies in `cream/` and `white/`; after adding or changing a drawing, run `python3 scripts/devata_images.py`.
- **`fonts/`** — the non-Devanagari and Latin fonts needed for multi-script typesetting (Tamil, Telugu, Kannada, Malayalam, Grantha, IAST). See [`fonts/README.md`](fonts/README.md).
- **`autocols.sty`** (root) — a small adaptive multi-column environment: single column by default, switching to multiple columns only when `\maxColumns` is raised.

## Building

The book is typeset with **XeLaTeX** (see the `% !TeX program = XeLaTeX` line at the top of every root `.tex` file), using `fontspec` for OpenType/Devanagari font handling. You will need:

- A TeX distribution with XeLaTeX (TeX Live or MiKTeX).
- The **Sanskrit 2003** font (the primary Devanagari face used throughout) installed system-wide, plus the scripts referenced by the multi-language styles (Tamil, Telugu, Kannada, Malayalam, Grantha — see `fonts/`).
- Standard LaTeX packages: `fontspec`, `xunicode`, `xltxtra`, `polyglossia`/Devanagari script support, `fancyhdr`, `titlesec`, `multicol`, `hyperref`, `pdfpages`, `wallpaper`.

To build a given edition, run XeLaTeX (ideally via `latexmk`) on the corresponding `.tex` file, e.g.:

```sh
latexmk -xelatex shloka.tex          # default edition -> shloka.pdf
latexmk -xelatex stotramahodadhi.tex # the full collection
latexmk -xelatex stotramahodadhi-itihaasa.tex  # the same, ornate Kindle Scribe edition (needs ../stotra-utils)
latexmk -xelatex shloka-6x9.tex      # 6x9in print edition
latexmk -xelatex shloka-kindle.tex   # Kindle paperback edition
```

`compilations/rebuildPDFs.bat` shows the same pattern applied to a couple of the thematic booklets (`stotramanjari`, `nityaparayanam`) — a batch script that `cd`s into each folder and reruns `latexmk -xelatex` on every `.tex` target there. It's Windows-specific but the underlying commands translate directly to any platform with `latexmk` installed.

`fix_incorrect_makaara_endings.py` is a small text-cleanup script that scans `.tex` files for `\fourlineindentedshloka` blocks and corrects a line-final अनुस्वार/म् (*makāra*) sandhi mistake — replacing a stray `म्` with `ं` when the following line doesn't start with a vowel. It's a one-off correction tool, not part of the regular build.

## History and acknowledgements

The prefaces to the first three editions (`preface-1e.tex`, `preface-2e.tex`, `preface.tex`) open with the same invocation to the guru-paramparā — *sadāśiva-samārambhāṃ śaṅkarācārya-madhyamām / asmad-ācārya-paryantāṃ vande guru-paramparām* — and are signed by the author, Karthik Raman.

The first edition (May 2008) describes the book's origin: it was primarily inspired by two things — the author's *thāthā's* (grandfather's) own handwritten collection of ślokas, made for his grandchildren, and the *mantrapushpam*, a compilation of Vedic mantras and stotras published by the Ramakrishna Mutt. The stated aim was simple: to gather stotras otherwise scattered across many separate books into one portable volume, entirely in Devanāgarī — the author notes having often had access to stotras only in Tamil script, and finding Devanāgarī "more conducive to correct pronunciation" — and simple enough that children could learn from it, singling out *Nāma Rāmāyaṇam* as one every child should be taught. The preface points to M. S. Subbulakshmi's renditions of many of these stotras as a model for both *bhakti* and correct pronunciation, while stressing that one's daily *nityakarma* — especially *sandhyāvandanam* — always takes precedence, quoting *vipro vṛkṣas tasya mūlaṃ ca sandhyā...* ("a brāhmaṇa is a tree, and sandhyā its root — protect the root, or neither branch nor leaf survives"). It closes by dedicating the book to Śrī Kṛṣṇa with the Gītā's own verse on offering all one's acts to him (*yat karoṣi yad aśnāsi...*, Bhagavad Gītā 9.27).

That first-edition preface also thanks: the [Sanskrit Documents website](http://sanskritdocuments.org/), source for almost all the texts in the book; the author's friend **Prasād**, "instrumental (and almost wholly responsible) for the improved formatting," whose XeLaTeX macros made the alignments possible; the **ITranslator** software and the release of **MiKTeX 2.7**, which prompted the move to XeLaTeX; the author's parents, his guru **Shri S. Ananthakrishnan**, and his *māmā*; **Sāketh**, thanked as inspirational; the author's mother, for encouragement and for proofreading (particularly the *Śyāmalā daṇḍakam*); and his wife, for her support throughout.

The second edition (February 2011) added several large stotras — *Saundarya Laharī*, *Saṅkṣepa Rāmāyaṇam*, and *Śiva Sahasranāmam* — splitting the book into two parts, with the longer stotras in the second. It thanks the author's father-in-law, **Shri N. Venugopālan**, for sending the text of some rare stotras; his wife, **Mādhuryā**, for meticulously proofreading *Saundarya Laharī*; and his mother, for suggesting the *Durgā Pañcaratnam* composed by the Mahāperiyavā (the Kāñcī Śaṅkarācārya).

The (revised) third edition preface is shorter, noting the addition of more stotras — *Kāmākṣī Suprabhātam*, *Dakṣiṇāmūrti Aṣṭakam*, *Santāna-gopāla Stotram*, *Dāmodarāṣṭakam*, *Āpaduddhāraṇa Dvādaśa-mukha Hanumān Stotram*, *Ranganātha Gadyam*, and enough *śatanāma* (108-name) stotras that they were moved into a section of their own — and thanks **Sāketh** again, this time by name for proofreading the *Gakārādi Gaṇapati Sahasranāma Stotram* and for encoding many of the *aṣṭottara-śatanāma* stotras.

The third edition is dated December 27, 2013. The book kept growing after that, to 730 pages by December 2026. It was then split in two: `स्तोत्रसङ्ग्रहः` went back to a list close to the third edition, as its fourth edition (`preface-revised.tex`), and the full collection became `स्तोत्रमहोदधिः` (`preface-mahodadhi.tex`).

Typesetting relies heavily on XeLaTeX and the Sanskrit 2003 font, with LaTeX macros originally developed by H. L. Prasād, and early-edition encoding done with Itranslator 2003 and the Mudgala Sanskrit input method.

## Usage

The compiled book is offered for personal use and study. Please see the colophon in `frontmatter.tex` for the project's stated terms ("For Personal Use Only — Not For Commercial Printing/Distribution").

## 📑 Index

**Jump to:** [What's here](#whats-here) · [The two books](#the-two-books) · [Format variants](#format-variants) · [Thematic compilations](#thematic-compilations) · [Shared build assets](#shared-build-assets) · [Building](#building) · [History and acknowledgements](#history-and-acknowledgements) · [Usage](#usage)

**All release PDFs:**

**`स्तोत्रसङ्ग्रहः`**

| Edition | PDF |
|---|---|
| Default digital | [📄 shloka.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka.pdf) |
| Print | [📄 shloka-print.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-print.pdf) |
| 6×9in trade paperback | [📄 shloka-6x9.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-6x9.pdf) |
| Kindle | [📄 shloka-kindle.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-kindle.pdf) |
| Kindle Scribe | [📄 shloka-kindle-scribe.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/shloka-kindle-scribe.pdf) |

**`स्तोत्रमहोदधिः`**

| Edition | PDF |
|---|---|
| Default digital | [📄 stotramahodadhi.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/stotramahodadhi.pdf) |
| Print | [📄 stotramahodadhi-print.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/stotramahodadhi-print.pdf) |
| Kindle | [📄 stotramahodadhi-kindle.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/stotramahodadhi-kindle.pdf) |
| Kindle Scribe (ornate) | [📄 stotramahodadhi-itihaasa.pdf](https://github.com/stotrasamhita/stotra-sangrahah/blob/master/stotramahodadhi-itihaasa.pdf) |

Thematic booklets, each with its own compiled PDFs: [compilations/](compilations/README.md#pdf-index) (9 booklets, 38 PDFs)

Every individual stotra as its own PDF, by deity: [stotras-pdf/](stotras-pdf/README.md) (A5/print) · [stotras-kindle-pdf/](stotras-kindle-pdf/README.md) (Kindle) · [stotras-kindle-scribe-pdf/](stotras-kindle-scribe-pdf/README.md) (Kindle Scribe) — ~275 stotras each

**Read it online, in multiple scripts:** [stotrasamhita.github.io/stotras](https://stotrasamhita.github.io/stotras/) — the web edition renders the text with a live Devanāgarī/Tamil/Telugu/Kannada/Malayalam/IAST script switcher. Currently a pilot covering the Hanuman and Dhyanam categories; the rest of the corpus will be added as the full-corpus build is finished.

---

*The README.md files on this repo were generated and beautified with Claude.*

## Indices of स्तोत्रमहोदधिः
`python3 scripts/indices.py` writes `stotra-data.tex` (metre, source and author under each title) and `indices-data.tex` (the indices at the
end of `stotramahodadhi-itihaasa.tex`) from `stotras.tex` and the stotra files. Run it after adding a stotra or changing a metadata block.
The indices by use come from three tables, one row per stotra and heading with the line that says so: `indices/phala.tsv` (फलसूची, what for), `indices/kala.tsv` (कालसूची, when, with the stotras for śrāddha) and `indices/kshetra.tsv` (क्षेत्रसूची, where). `python3 scripts/phala.py` checks the quotes; `python3 scripts/phala.py kala --list > indices/kala.md` writes the readable list, and the same for the other two.
The daily verses in `NityaShloka.tex` are indexed one by one, under नित्यस्मरणानि.
`--report` lists what it worked out itself, and where the recorded metre and the scanned one differ. `scripts/chandas.py FILE` scans one stotra.

## Verses of the Vālmīki and Adhyātma Rāmāyaṇas

The numbered verses (`%5-13-59`, `%1-44`, or a printed number) come from [ValmikiRamayanam-GitaPress](https://github.com/stotrasamhita/ValmikiRamayanam-GitaPress), [AdhyatmaRamayanam](https://github.com/stotrasamhita/AdhyatmaRamayanam) and [Bhagavatam-GitaPress](https://github.com/stotrasamhita/Bhagavatam-GitaPress). **Correct them there, not here:** once a day `sync_verses.py` of [stotra-utils](https://github.com/stotrasamhita/stotra-utils) copies the verses that have changed and pushes them to this repository. `source-files.tsv` lists the files this applies to (add a new one there), `source-exceptions.tsv` the verses that differ on purpose. Ādityahṛdayam and Brahmakṛta-Rāmastava follow the recited text and are left out; the readings of the edition are in their footnotes.
