import csv
import io
from typing import List, NamedTuple
from .load import InputError, MAX_INPUT_BYTES


class Clip(NamedTuple):
    row: int
    clip: str
    start: str
    end: str


def escape(value: str) -> str:
    return value[:40].encode("unicode_escape").decode("ascii") + ("..." if len(value) > 40 else "")


def parse_clips(text: str) -> List[Clip]:
    previous_limit = csv.field_size_limit()
    try:
        csv.field_size_limit(max(previous_limit, MAX_INPUT_BYTES))
        reader = csv.reader(io.StringIO(text, newline=""), strict=True)
        header = next(reader, [])
        if not header:
            raise InputError("input is empty")
        if len(set(header)) != len(header):
            raise InputError("duplicate column")
        for name in ("clip", "start", "end"):
            if name not in header:
                raise InputError("missing column " + name)
        clips = []  # type: List[Clip]
        for row, cells in enumerate(reader, 1):
            if len(cells) != len(header):
                raise InputError("row has the wrong number of fields")
            name = cells[header.index("clip")]
            clips.append(Clip(row, escape(name) if name else "-", cells[header.index("start")], cells[header.index("end")]))
        return clips
    except csv.Error:
        raise InputError("not valid CSV") from None
    finally:
        csv.field_size_limit(previous_limit)
