"""Keep data that only Rubin data rights holders may access out of Git.

Checks the names of the files Git tracks: tables of catalog entries (fluxes,
shapes, coordinates) and FITS images stay on the Rubin Science Platform.
It does not read the files, so notebook outputs still need a look by eye.
"""
from pathlib import PurePosixPath
import subprocess

SUFFIXES = {'.parquet', '.parq', '.pq', '.fits', '.fz', '.feather', '.arrow',
            '.h5', '.hdf5', '.pkl', '.pickle', '.npy', '.npz', '.votable'}
NAMES = {'case_files.csv'}
FOLDERS = {'private'}

tracked = subprocess.run(['git', 'ls-files', '-z'], check=True, capture_output=True,
                         text=True).stdout.split('\0')[:-1]
found = []
for name in tracked:
    path = PurePosixPath(name)
    if (path.name in NAMES or FOLDERS & set(path.parts)
            or SUFFIXES & {s.lower() for s in path.suffixes}):
        found.append(name)

for name in found:
    print(f'Not allowed in the repository: {name}')
print(f'Checked {len(tracked)} tracked files; {len(found)} not allowed.')
raise SystemExit(bool(found))
