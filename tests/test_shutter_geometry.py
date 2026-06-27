from msa_planning_toolkit import Shutter, gaussian_throughput, point_through


def test_point_through_center_and_bar():
    s = Shutter()
    assert point_through(0.0, 0.0, s) == 1.0
    # one full pitch away in x is on the next shutter / bar, so blocked
    assert point_through(s.pitch_x, 0.0, s) == 0.0


def test_gaussian_throughput_in_bounds():
    s = Shutter()
    t = gaussian_throughput(0.0, 0.0, 0.1, s)
    assert 0.0 < t <= 1.0


def test_gaussian_throughput_decreases_with_offset():
    s = Shutter()
    center = gaussian_throughput(0.0, 0.0, 0.1, s)
    offset = gaussian_throughput(0.12, 0.0, 0.1, s)
    assert center > offset


def test_compact_centered_source_passes_most_flux():
    s = Shutter()
    # a very compact, centered source should pass essentially all of its flux
    assert gaussian_throughput(0.0, 0.0, 0.02, s) > 0.99


def test_bar_width_consistency():
    s = Shutter()
    assert abs(s.bar_x - (s.pitch_x - s.open_x)) < 1e-12
    assert abs(s.bar_y - (s.pitch_y - s.open_y)) < 1e-12
