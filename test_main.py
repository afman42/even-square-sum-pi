import subprocess
import sys
from pathlib import Path

sys.set_int_max_str_digits(0)
main = Path(__file__).with_name("main.py")
huge = 10**6000 + 2
cases = [
    (b"1 2 3 4", 20),
    (b"3 5 7", 0),
    (b"-2 0 5 10", 104),
    (b"", 0),
    (b" \t\n", 0),
    (b"+2 -4 -0 0006\r\n-3", 56),
    (f"{huge} -{huge} {huge + 1}".encode(), 2 * huge**2),
    (b"-2 3 0 4 " * 100000, 2000000),
]
for data, expected in cases:
    result = subprocess.run(
        [sys.executable, str(main)], input=data, capture_output=True, check=True
    )
    assert result.stdout == f"{expected}\n".encode(), data[:80]
    assert result.stderr == b"", result.stderr
print(f"PASS: {len(cases)} stdin cases")
