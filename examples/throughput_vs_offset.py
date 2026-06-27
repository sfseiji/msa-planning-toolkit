"""Print NIRSpec MSA throughput vs source offset along the dispersion (x) axis.

Run from the repo root:
    PYTHONPATH=src python examples/throughput_vs_offset.py
or, after `pip install -e .`:
    python examples/throughput_vs_offset.py
"""

from msa_planning_toolkit import Shutter, gaussian_throughput


def main() -> None:
    s = Shutter()
    fwhm = 0.10  # arcsec, example compact source

    print(
        f"Shutter open area: {s.open_x:.3f} x {s.open_y:.3f} arcsec "
        f"(bar_x={s.bar_x:.3f}, bar_y={s.bar_y:.3f})"
    )
    print(f"Source FWHM: {fwhm:.3f} arcsec\n")
    print(f"{'dx (arcsec)':>12} | {'throughput':>10}")
    print("-" * 27)

    steps = 11
    dx_min, dx_max = -0.15, 0.15
    for i in range(steps):
        dx = dx_min + (dx_max - dx_min) * i / (steps - 1)
        t = gaussian_throughput(dx, 0.0, fwhm, s)
        print(f"{dx:12.3f} | {t:10.3f}")


if __name__ == "__main__":
    main()
