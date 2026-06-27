"""NIRSpec MSA shutter geometry and source throughput.

All dimensions are in arcseconds on the sky. The default shutter dimensions are
approximate, widely-quoted public NIRSpec MSA values, provided only as sensible
defaults. Verify them against current instrument documentation before using any
result for real observation planning.

Conventions:
    x = dispersion direction (the narrow shutter axis)
    y = spatial / cross-dispersion direction
    offsets (dx, dy) are measured from the center of a single open shutter.
"""

from dataclasses import dataclass
from math import erf, log, sqrt

# Approximate public NIRSpec MSA shutter values (arcsec). Refine before science use.
DEFAULT_PITCH_X = 0.267  # dispersion-direction pitch (open width + bar)
DEFAULT_PITCH_Y = 0.528  # spatial-direction pitch
DEFAULT_OPEN_X = 0.20    # open width along the dispersion axis
DEFAULT_OPEN_Y = 0.46    # open width along the spatial axis

# FWHM = 2 * sqrt(2 * ln 2) * sigma  ->  sigma = FWHM * _FWHM_TO_SIGMA
_FWHM_TO_SIGMA = 1.0 / (2.0 * sqrt(2.0 * log(2.0)))


@dataclass
class Shutter:
    """A single MSA shutter, described by its pitch and open dimensions (arcsec)."""

    pitch_x: float = DEFAULT_PITCH_X
    pitch_y: float = DEFAULT_PITCH_Y
    open_x: float = DEFAULT_OPEN_X
    open_y: float = DEFAULT_OPEN_Y

    @property
    def bar_x(self) -> float:
        """Opaque bar width along the dispersion axis (arcsec)."""
        return self.pitch_x - self.open_x

    @property
    def bar_y(self) -> float:
        """Opaque bar width along the spatial axis (arcsec)."""
        return self.pitch_y - self.open_y


def _gaussian_fraction(center: float, half_width: float, sigma: float) -> float:
    """Fraction of a 1-D Gaussian (mean ``center``, std ``sigma``) that falls
    within the interval ``[-half_width, +half_width]``."""
    if sigma <= 0:
        return 1.0 if abs(center) <= half_width else 0.0
    upper = (half_width - center) / (sqrt(2.0) * sigma)
    lower = (-half_width - center) / (sqrt(2.0) * sigma)
    return 0.5 * (erf(upper) - erf(lower))


def point_through(dx: float, dy: float, shutter: Shutter = None) -> float:
    """Return 1.0 if a point source at offset ``(dx, dy)`` from the shutter
    center lands on the open area, else 0.0."""
    s = shutter or Shutter()
    on_open = abs(dx) <= s.open_x / 2.0 and abs(dy) <= s.open_y / 2.0
    return 1.0 if on_open else 0.0


def gaussian_throughput(
    dx: float, dy: float, fwhm: float, shutter: Shutter = None
) -> float:
    """Fraction of a circular 2-D Gaussian source passing through the open shutter.

    Parameters
    ----------
    dx, dy : float
        Source centroid offset from the shutter center (arcsec).
    fwhm : float
        Source full width at half maximum (arcsec). Use the effective on-sky size
        (PSF for a point source, or PSF convolved with the intrinsic size).
    shutter : Shutter, optional
        Shutter geometry. Defaults to approximate public NIRSpec MSA values.

    Returns
    -------
    float
        Throughput in [0, 1]: the open-shutter fraction of the source flux. This
        is geometric only; it does not include slit losses outside the shutter,
        diffraction at the bar edges, or detector effects.
    """
    s = shutter or Shutter()
    sigma = fwhm * _FWHM_TO_SIGMA
    fx = _gaussian_fraction(dx, s.open_x / 2.0, sigma)
    fy = _gaussian_fraction(dy, s.open_y / 2.0, sigma)
    return fx * fy
