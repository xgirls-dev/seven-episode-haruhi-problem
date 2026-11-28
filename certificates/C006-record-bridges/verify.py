"""Re-decompose the 98 catalogue words and search deletions and de Bruijn bridges."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"


def check_manifest():
    for line in SUMS.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name[1:] if name.startswith((" ", "*")) else name
        actual = sha256((HERE / name).read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def load_shortcut():
    sys.path.insert(0, str(ROOT / "continuation"))
    spec = spec_from_file_location("shortcut_records", ROOT / "continuation/shortcut-records.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    started = time.time()
    check_manifest()
    shortcut = load_shortcut()
    euler = shortcut.load_euler()
    words = [line.strip() for line in shortcut.CATALOGUE.read_text().splitlines() if line.strip()]
    if len(words) != 98:
        raise SystemExit(f"Expected 98 words, found {len(words)}")
    walks = 0
    for number, word in enumerate(words, 1):
        report, _path = shortcut.analyse_word(word, euler.classes, (1, 2, 3), skip_shortcuts=False)
        if report.get("decomposition") != "ok" or report.get("rebuiltLength") != 5905:
            raise SystemExit(f"Word {number} did not rebuild to 5905")
        if not report.get("rebuiltMatchesCover"):
            raise SystemExit(f"Word {number} rebuild missed a permutation")
        for width in (1, 2, 3):
            if report.get(f"deletionWidth{width}") is not None:
                raise SystemExit(f"Word {number} survives a width-{width} deletion")
        if report.get("stateCut") is not None or report.get("shortcutCandidates") != 0:
            raise SystemExit(f"Word {number} has a surviving splice or bridge")
        if "shortcutWord" in report:
            raise SystemExit(f"Word {number} produced a shorter word")
        walks += report.get("shortcutStats", {}).get("walks", 0)
    if walks < 1000000:
        raise SystemExit(f"Bridge search inspected only {walks} walks")
    elapsed = time.time() - started
    print(f"C006 holds. 98 words rebuild to 5905, {walks} bridges inspected, none kept, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
