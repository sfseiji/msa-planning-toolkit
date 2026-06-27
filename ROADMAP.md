# Roadmap

This toolkit is being built up from internal NIRSpec MSA planning tools, releasing only generic, public methodology. Status reflects what is in the public package, not internal work.

## v0.0.x (current)
- [x] Shutter geometry: pitch, open area, bars (approximate public defaults)
- [x] Source throughput vs position within a shutter (Gaussian source)
- [x] Tests and a worked example for the above

## v0.1 — shutter and throughput
- [ ] Throughput maps across a 2-D grid of source positions
- [ ] Helper to summarize light lost to shutter bars for a given source size

## v0.2 — dither and sub-shutter stepping
- [ ] Coverage and throughput for arbitrary step patterns
- [ ] Compare patterns across the full-throughput vs sampling vs coverage trade-off

## v0.3 — spectral trace and detector gaps
- [ ] Predict where a target's trace falls on the detector per grating and filter
- [ ] Flag wavelengths lost to the detector gap

## v0.4 — lensed survey area
- [ ] Estimate survey area above a magnification threshold behind a lensing cluster

## Beyond
- [ ] Packaging and PyPI release
- [ ] Documentation site and worked examples on public datasets
