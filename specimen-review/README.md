# Two shell records share a number. Are they duplicates?

A curator receives nine fictional shell-collection rows. Two repeat exactly, two differ only in their occurrence identifiers, and two describe different valve preparations filed under catalog number **014**. Each comparison calls for a different handoff to the next curator.

[Download the workbook and Darwin Core practice archive](https://github.com/bulldo-gs/museum-image-register/releases/tag/2026-12-02-specimen-review)

## Work through the curator’s queue

Open **curator-review.xlsx** in Google Sheets (**File → Import → Upload**) or in a local spreadsheet application. On **Curator handoff**, use the two yellow decision columns to record the next action and the tray card, register entry or other evidence that supports it. The **Occurrences** tab preserves record order and the catalog numbers as text. Source row numbers below include the header.

| Rows | What the supplied fields show | What the next curator should check |
| --- | --- | --- |
| 2 and 3 | Every field matches, including the occurrence ID and catalog number 007. | Check the register and export history before marking an accidental second export. |
| 4 and 5 | The occurrence IDs differ. All seven other supplied fields match. | Compare tray cards or source images before interpreting the two IDs. |
| 6 and 7 | Both use 014 in DEMO/SHELL. The preparations say left valve and right valve, and the record numbers differ. | Preserve both rows and verify the relationship between the objects or parts. |
| 8 and 9 | Each catalog number is blank. | Look up each row separately. A blank supplies no shared identifier. |
| 6 and 10 | Both display 014, but row 10 belongs to DEMO/TEACH. | Compare the institution and collection namespace before assigning any shared-number finding. |

**Pass it to a second curator.** Make a copy. Suppose the tray card confirms row 5 is a fragment. Change **Occurrences!G5** from `dry shell` to `fragment`. The handoff for rows 4 and 5 changes from an identifier-only candidate to **Shared catalog number; records differ**. The other four worksheet findings stay the same. Add the source of the correction in the handoff. These are practice decisions about records. Physical specimen identity needs evidence from the collection.

## Repeat the check with a Darwin Core reader

Extract **specimen-review-kit.zip**. In that folder, use Python with [python-dwca-reader](https://github.com/BelgianBiodiversityPlatform/python-dwca-reader) installed. The inner **shell-occurrences.zip** is the teaching Darwin Core Archive, with the unchanged occurrence table and its field mapping. Its deliberately repeated identifier is part of the exercise.

```sh
python3 -m pip install python-dwca-reader==0.17.1
python3 review_occurrences.py shell-occurrences.zip
```

The program reads each row in order, including repeated occurrence IDs. It groups rows by institution, collection and catalog number, then compares every mapped field. Only `occurrenceID` is excluded for the identifier-only finding. A missing required key gets its own unresolved entry. The command reports each compared pair and its differing field names. It leaves the source archive intact. Use it with the supplied eight-term occurrence table and a single header row.

To hand over a second archive, export only the edited **Occurrences** tab as tab-separated text, preserving the column order and leading zeros. Name the file `occurrence.tsv`. Place the supplied `meta.xml` next to it in a new working folder and run:

```sh
python3 -m zipfile -c second-pass.zip meta.xml occurrence.tsv
python3 /path/to/review_occurrences.py second-pass.zip
```

Rows 4 and 5 should now name **occurrenceID, preparations** as the differing fields. Keep the original archive and handoff for comparison.

A GBIF community practitioner describes duplicate rows that a full-row comparison misses when identifiers differ. TaxonWorks documents how collection objects can share a catalog number. The exercise uses original synthetic data and has no collection locations or personal information. [Practitioner’s worked example](https://discourse.gbif.org/t/how-to-find-strict-duplicates-in-a-darwin-core-table/5429) · [TaxonWorks import guide](https://docs.taxonworks.org/guide/import) · [TDWG Darwin Core text guide](https://dwc.tdwg.org/text/)
