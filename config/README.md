# Edit the register in Google Sheets

Open `register.xlsx` in Sheets. The archive ID cells are text so **007** stays three characters. For additional rows, format the ID column as plain text before typing. Export the Register sheet as CSV and save it as `config/register.csv`. Open the exported CSV in a text editor and check that the zeros survived.

Use the exact headers `capture,archive_id,view`. Put each input image directly in `captures/`. Use the filename including its extension. Give each row a 3–12 digit ID and either `main` or `detail`. The workflow accepts JPG, JPEG, PNG, TIF and TIFF and preserves the source bytes.

The practice sheet makes `ARC-007.jpg` and `ARC-014_d.jpg`. Setting both rows to `007,main` would request the same output twice. The preflight rejects that register before copying either image.
