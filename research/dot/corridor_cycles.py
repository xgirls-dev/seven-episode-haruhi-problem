"""Generate the catalogue format read by verify-u22-cover and verify-u22-fill."""
from hashlib import sha256
from subprocess import run, PIPE

from u24_chain_bank import SRC, require

CYCLES = r"""
const { rings, rotors, pathFrom } = require("./research/dot/verify-u22-ring.js");
function* permutations(s, prefix = "") {
  if (!s) yield prefix;
  for (let i = 0; i < s.length; ++i)
    yield* permutations(s.slice(0, i)+s.slice(i+1), prefix+s[i]);
}
const mask = ids => ids.reduce((m, i) => m | (1n << BigInt(i)), 0n).toString(16);
const extra = new Set();
for (const s of permutations("1234567"))
  extra.add(mask(pathFrom([[-1, "3555355535553555"]], s).ids));
for (const [k, list] of [rings.map(mask), rotors.map(mask), extra].entries())
  for (const m of list) console.log(k, m);
"""


def catalogue(directory):
    data = run(["node", "-"], input=CYCLES, cwd=SRC.parents[1], text=True, check=True,
               stdout=PIPE).stdout.encode("ascii")
    require(sha256(data).hexdigest() ==
            "2f31575e43bd9082bde504600d47b9d3212835bb0cefab4f5bef1661e2fec5f6",
            "cycle digest")
    path = directory / "pure-cycles"
    path.write_bytes(data)
    return path
