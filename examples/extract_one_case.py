"""Extract a single self-contained example case from the released demo packs."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract one Geo2Flow demo case for inspection.")
    parser.add_argument("--case", type=int, default=800, help="Case identifier in data/manifests/demo_cases.csv.")
    parser.add_argument("--output", default=str(ROOT / "data" / "one_example_case"), help="Directory for extracted NPZ files.")
    args = parser.parse_args()
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    for field in ("U", "V", "P"):
        source = ROOT / "data" / "demo_cases" / f"flow_{field}_12cases_32x24_550steps.npz"
        with np.load(source, allow_pickle=False) as pack:
            indices = np.flatnonzero(pack["case_num"] == args.case)
            if len(indices) != 1:
                raise ValueError(f"Case {args.case} is not uniquely available in {source.name}.")
            index = int(indices[0])
            arrays = {name: pack[name][index:index + 1] if pack[name].ndim and pack[name].shape[0] == len(pack["case_num"]) else pack[name] for name in pack.files}
        destination = output / f"case_{args.case}_{field}.npz"
        np.savez_compressed(destination, **arrays)
        print(f"WROTE {destination}")


if __name__ == "__main__":
    main()
