# Make museum image access copies from a spreadsheet

A digitization team has two capture filenames, **east.jpg** and **desk.jpg**. Its Google Sheet assigns the map case archive ID **007** and the desk detail **014**. This Snakemake workflow checks the entire register for duplicate output names before copying any image. Sources stay in place. The two fictional Ferry Point archive cards are original bulldo.gs teaching materials released under the MIT license.

## Try the handover

Use Python with Snakemake 9.27.2 installed. For an isolated installation with uv, run `uv tool install snakemake==9.27.2`. Run the workflow from the project root.

1. Run `snakemake --cores 1 --config register=.test/collision.csv` in a fresh clone. Two captures request `ARC-007.jpg`. Read the row number in the error and verify that no `results/` directory was created.
2. Open the workbook in Google Sheets. The corrected CSV assigns the desk **014**, **detail**. To rehearse a receiver change, change the desk view to **main**, export the register and check the digits. See the [editable register and export instructions](config/README.md).
3. Run `snakemake --cores 1`. Open the two images inside the batch in `results/`. The map case is `ARC-007.jpg`. With the included register the desk is `ARC-014_d.jpg`. The receiver’s edit changes it to `ARC-014.jpg`.
4. Run `sha256sum captures/*.jpg results/*/*.jpg` on Linux, or `shasum -a 256 captures/*.jpg results/*/*.jpg` on macOS. Each input matches its named access copy. An edit to the CSV creates a separate batch directory on the next successful run.

Treat `results/` as generated output. Keep original captures and your register outside it. The workflow runs locally. The naming scheme here is fictional. CDLI documents its own spreadsheet-to-image handover in its [image acquisition and processing guide](https://cdli.earth/docs/images-acquisition-and-processing#files-renaming).

[Import the same teaching photos into a Tropy project](https://bulldo.gs/demos/tropy-photo-import/?utm_source=github&utm_medium=workflow&utm_campaign=museum-image-register#archive-access-copies).

## Review the collection record behind an image

Two shell records share a catalog number. Their preparation notes may identify different objects even when their filenames look alike. Compare the record fields in Google Sheets, then hand the reviewed occurrence table to a second curator. [Darwin Core specimen review](specimen-review/README.md)

## Give the images to a second registrar

Use the two access copies and their accession mapping to rehearse a museum transfer. The second registrar checks a SHA-256 BagIt package, records independent file checks in an editable spreadsheet, and investigates an altered, missing or renamed desk scan. [Get the transfer bag and receiving spreadsheet](https://github.com/bulldo-gs/museum-image-register/releases/tag/2026-12-02-ferry-point-transfer) · [Follow the registrar’s validation steps](transfer/README.md)
