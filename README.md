# timecode-check

Catch impossible drop-frame labels and reversed clip in/out points in a CSV clip list before an edit or export trips on them.

[![Checks](https://github.com/bde-labs/timecode-check/actions/workflows/checks.yml/badge.svg)](https://github.com/bde-labs/timecode-check/actions/workflows/checks.yml) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![Zero Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen) ![MIT License](https://img.shields.io/badge/license-MIT-green)

## Quickstart

```sh
# Run once without installing
uvx --from git+https://github.com/bde-labs/timecode-check timecode-check --rate 29.97 clips.csv

# Or install the command
pipx install git+https://github.com/bde-labs/timecode-check

# Or run from a clone
git clone https://github.com/bde-labs/timecode-check.git && cd timecode-check
python3 -B -m timecode_check --rate 29.97 samples/df2997.csv
bash check    # unit tests plus the sample runs
```

Exit 0:

```console
$ python3 -B -m timecode_check --rate 29.97 samples/df2997.csv
row 1: Sample hour mark: frames: 107891 107892 1
row 2: Sample ten minutes: frames: 0 17982 17982
row 3: Sample minute: frames: 1799 1800 1
row 4: Sample hour: frames: 0 107892 107892
summary: 0 findings in 4 clips at 29.97 fps
```

Exit 1:

```console
$ python3 -B -m timecode_check --rate 29.97 samples/bad.csv
row 1: Sample frame 45: start: bad-field: frames 45 is not below 30
row 2: Sample hours: start: bad-field: hours 24 is above 23
row 2: Sample hours: end: bad-field: hours 24 is above 23
row 3: Sample shape: start: bad-field: not a timecode shape
row 3: Sample shape: end: bad-field: not a timecode shape
row 4: Sample missing label: start: nonexistent-df-label: label 00:01:00;00 does not exist at 29.97 fps
row 5: Sample reversed: end: end-not-after-start: end frame 300 is not after start frame 600
row 6: Sample equal: end: end-not-after-start: end frame 900 is not after start frame 900
row 7: Sample drop form: frames: 3598 3746 148
row 8: Sample minutes: start: bad-field: minutes 60 is above 59
row 9: Sample good: frames: 30 60 30
file: mixed-separators: first ':' timecode on row 1, first ';' timecode on row 4
summary: 10 findings in 9 clips at 29.97 fps
```

## Details

Check CSV clip lists offline. Use synthetic data only: made-up clip names, no team or player names, and no game data.

From this directory, run `python3 -B -m timecode_check.cli --rate 29.97 samples/df2997.csv`. Use `-` as the file to read standard input. The closed rate list is 23.976, 24, 25, 29.97, 30, 50, 59.94, and 60; 119.88 is not supported. Drop-frame is allowed only at 29.97 (2 labels) and 59.94 (4 labels). A `:` label at either rate is valid non-drop.

The drop-frame rule is written from its plain statement, with no code or text from FFmpeg, gpac, CCExtractor, OpenTimelineIO, or SMPTE ST 12-1. Whether OpenTimelineIO rejects non-existent drop-frame labels was not checked. This tool does not read video, EDL, FCPXML, AAF, or Sportscode XML.

Exit code 0 means no findings; 1 means findings were reported; 2 means an argument or input error.

## Contributing

Report bugs and false positives at https://github.com/bde-labs/timecode-check/issues. Ask questions and propose rules at https://github.com/bde-labs/timecode-check/discussions. Run `bash check` before you open a pull request.
