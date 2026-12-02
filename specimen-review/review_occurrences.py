"""Read a local Darwin Core teaching archive; print candidate pairs and missing keys."""
import argparse
import csv
from itertools import combinations
import sys
from dwca.read import DwCAReader

DWC = 'http://rs.tdwg.org/dwc/terms/'
ID = DWC + 'occurrenceID'
SCOPE = tuple(DWC + name for name in ('institutionCode', 'collectionCode', 'catalogNumber'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', help='Local occurrence-core ZIP, one header row')
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
    writer.writerow(['source row', 'other row', 'finding', 'differing fields or missing keys'])
    groups = {}
    with DwCAReader(args.archive, skip_metadata=True) as archive:
        for term in (ID, *SCOPE):
            if not archive.core_contains_term(term):
                parser.error(f'Missing mapped term {term}')
        for row_number, row in enumerate(archive, start=2):
            if row.rowtype != DWC + 'Occurrence':
                parser.error('Expected an Occurrence core')
            missing = [key for key in (ID, *SCOPE) if not row.data.get(key, '').strip()]
            if missing:
                writer.writerow([row_number, '', 'Unresolved blank', ', '.join(k.removeprefix(DWC) for k in missing)])
                continue
            key = tuple(row.data[k] for k in SCOPE)
            groups.setdefault(key, []).append((row_number, row.data))

    for members in groups.values():
        for (left_no, left), (right_no, right) in combinations(members, 2):
            differences = [k for k in left if left[k] != right[k]]
            if not differences:
                verdict = 'Exact row repeat'
            elif differences == [ID]:
                verdict = 'Candidate: occurrenceID only'
            else:
                verdict = 'Shared catalog number; records differ'
            writer.writerow([left_no, right_no, verdict,
                             ', '.join(k.removeprefix(DWC) for k in differences)])


if __name__ == '__main__':
    main()
