import sys
from pathlib import Path

try:
    sys.set_int_max_str_digits(0)
except (AttributeError, ValueError):
    pass


def solve(raw):
    total = 0
    for token in raw.split():
        if token[-1] % 2 == 0:
            total += int(token) ** 2
    return str(total) + "\n"


files = [file for file in Path("/input").glob("*.in") if file.is_file()]
if files:
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    for file in files:
        (output / (file.stem + ".out")).write_text(
            solve(file.read_bytes()), encoding="ascii"
        )
else:
    sys.stdout.write(solve(sys.stdin.buffer.read()))
