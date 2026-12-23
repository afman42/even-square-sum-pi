import shutil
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

input_dir, output_dir = Path("/input"), Path("/output")
assert not input_dir.exists() and not output_dir.exists(), "Test needs unused channels"
input_dir.mkdir()
try:
    (input_dir / "ignored.in").mkdir()
    file_cases = {"t1": (b"-2 0 5 10", b"104\n"), "empty": (b"", b"0\n"),
                  "odd": (b"3 5 7", b"0\n")}
    for name, (raw, _) in file_cases.items():
        (input_dir / f"{name}.in").write_bytes(raw)
    result = subprocess.run(
        [sys.executable, str(main.resolve())], input=b"2", capture_output=True, cwd="/"
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout == result.stderr == b""
    assert {file.name for file in output_dir.iterdir()} == {
        f"{name}.out" for name in file_cases
    }
    for name, (_, expected) in file_cases.items():
        assert (output_dir / f"{name}.out").read_bytes() == expected
    for name in file_cases:
        (input_dir / f"{name}.in").unlink()
    result = subprocess.run(
        [sys.executable, str(main.resolve())], input=b"1 2 3 4", capture_output=True,
        check=True, cwd="/"
    )
    assert result.stdout == b"20\n" and result.stderr == b""
    print("PASS: multi-file channels, directory ignored, stdin fallback")
finally:
    shutil.rmtree(input_dir)
    if output_dir.exists():
        shutil.rmtree(output_dir)
