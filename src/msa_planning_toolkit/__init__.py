"""msa-planning-toolkit: open utilities for JWST NIRSpec MSA observation planning.

Early-stage. The first module covers shutter geometry and source throughput as a
function of position within a shutter. See ROADMAP.md for what is planned next.
"""

from .shutter_geometry import Shutter, gaussian_throughput, point_through

__all__ = ["Shutter", "gaussian_throughput", "point_through"]
__version__ = "0.0.1"
