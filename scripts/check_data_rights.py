"""Keep data that only Rubin data rights holders may access out of Git.

Checks the names of the files Git tracks: tables of catalog entries (fluxes,
shapes, coordinates) and FITS images stay on the Rubin Science Platform.
A CSV file is allowed only if it is listed in CSV_ALLOWED.
It does not read the files, so notebook outputs still need a look by eye.
"""
from pathlib import PurePosixPath
import subprocess

SUFFIXES = {'.parquet', '.parq', '.pq', '.fits', '.fz', '.feather', '.arrow',
            '.h5', '.hdf5', '.pkl', '.pickle', '.npy', '.npz', '.votable',
            '.vot', '.ecsv', '.tsv'}
# Schemas, documented issues, fields, and aggregates over many objects
CSV_ALLOWED = {
    '0_getting_started/03_to_04_fields.csv',
    '0_getting_started/05_crowding.csv',
    '0_getting_started/dp1_column_ranges.csv',
    '0_getting_started/dp1_tap_schema_columns.csv',
    '0_getting_started/dp2_column_issues.csv',
    '0_getting_started/dp2_column_ranges.csv',
    '0_getting_started/dp2_tap_schema_columns.csv',
    '0_getting_started/sdm_schemas_lsst_io_dp2.csv',
    'scripts/rubin_docs_read.csv',
}
FOLDERS = {'private'}

tracked = subprocess.run(['git', 'ls-files', '-z'], check=True, capture_output=True,
                         text=True).stdout.split('\0')[:-1]
found = []
for name in tracked:
    path = PurePosixPath(name)
    suffixes = {s.lower() for s in path.suffixes}
    if (FOLDERS & set(path.parts) or SUFFIXES & suffixes
            or '.csv' in suffixes and name not in CSV_ALLOWED):
        found.append(name)

for name in found:
    print(f'Not allowed in the repository: {name}')
print(f'Checked {len(tracked)} tracked files; {len(found)} not allowed.')
raise SystemExit(bool(found))
