# Receive the Ferry Point image transfer

The sending registrar has two images and a spreadsheet. The receiving registrar needs to establish that both access copies arrived intact and still correspond to the intended records. Download both files from the [Ferry Point transfer release](https://github.com/bulldo-gs/museum-image-register/releases/tag/2026-12-02-ferry-point-transfer).

| Source capture | Archive ID | View | Expected file in the bag |
| --- | --- | --- | --- |
| `east.jpg` | `007` | Main | `data/access-copies/ARC-007.jpg` |
| `desk.jpg` | `014` | Detail | `data/access-copies/ARC-014_d.jpg` |

## Receive a copy

1. Save `ferry-point-bag.zip` and `receiver-register.xlsx` separately. Extract the ZIP to a new folder. Keep the original transfer ZIP for comparison.
2. From the extracted folder’s parent, run the Library of Congress BagIt validator. With `bagit` 1.9.0 installed, use `bagit.py --validate ferry-point-bag`. Alternatively, `uv tool run --from bagit==1.9.0 bagit.py --validate ferry-point-bag` uses an isolated installation. A valid bag returns exit code 0. The command checks all three payload files and the tag checksums.
3. Open `ferry-point-bag/data/accession-register.csv` as text and compare each source filename, archive ID and view with the table. Open the two images to identify the archive card and desk detail. When importing this CSV into Sheets, turn off conversion of text to numbers to preserve `007` and `014`. The accompanying workbook already stores them as text.
4. In `ferry-point-bag`, compute fresh hashes of the **received** images with `sha256sum data/access-copies/*.jpg` on Linux or `shasum -a 256 data/access-copies/*.jpg` on macOS. Open `receiver-register.xlsx` in Google Sheets, Excel or LibreOffice. In the blue cells, enter each received path (starting with `data/`) and its computed SHA-256. Each row should show **Match**. Keep this editable receipt outside the bag.

## Rehearse a discrepancy

Make a separate disposable extraction for each case. Keep the first extraction intact.

- **Changed bytes.** Change one byte in a duplicate of the desk image inside the test bag. A same-size change passes a size comparison and fails full SHA-256 validation. The receipt shows **Check bytes** when you enter its new digest.
- **Missing scan.** Move the desk image outside the test bag. Validation fails even though the other image is intact. Leave the missing file’s receipt blank and record the missing path for the sender.
- **Renamed scan.** Rename `ARC-014_d.jpg` to `ARC-014.jpg` inside a fresh test bag. Validation reports a missing expected file and an unexpected file. Its digest is unchanged. The receiver sheet flags **Check path**. Request clarification before assigning a different view to that archive ID.

A successful checksum comparison establishes agreement with the sender’s manifest. The original register and visual review establish which object the image depicts. The National Library of New Zealand describes [fixity checks for digital collections](https://natlib.govt.nz/services/digital-collections). University of Georgia Libraries documents its [operational BagIt validation step](https://github.com/uga-libraries/born-digital-accessioning/blob/main/fixity.md).

## Prepare the transfer again

Run this from the repository root with the included register or your edited version of it.

```sh
uv tool run --with openpyxl==3.1.5 --from snakemake==9.27.2 snakemake --cores 1 transfer
```

The original workflow checks for filename collisions and builds access copies. The optional `transfer` target uses that same mapping to write the bag ZIP and a separate receipt workbook under `results/<register hash>/`. Changing the desk view to `main` in your sender register produces a new transfer where `ARC-014.jpg` is the expected filename. The supplied release uses `detail`.

The ZIP contains a [BagIt 1.0](https://www.rfc-editor.org/rfc/rfc8493) directory with a SHA-256 manifest, the two access images, their three-column source register expanded with the access-copy path, and the project's MIT license. The fictional archive cards and teaching material are by bulldo.gs. [Validation tool](https://github.com/LibraryOfCongress/bagit-python) · [Project license](../LICENSE)
