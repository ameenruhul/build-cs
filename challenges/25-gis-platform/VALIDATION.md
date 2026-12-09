# Validation — Geographic Information System

No tests have been run yet. This is a student-fillable validation plan. Record actual results and preserve failures; never infer success from generated output.

## Milestone acceptance checklist

- [ ] M1: **Vector data** — Load GeoJSON and calculate bounds/areas under defined CRS assumptions; test simple geometries.
- [ ] M2: **Spatial queries** — Implement spatial indexing and predicates; compare with brute-force results.
- [ ] M3: **Raster processing** — Read a supported raster and perform sampling or zonal statistics; verify synthetic grids.
- [ ] M4: **Map demo** — Display or export a public-data map with queries and CRS transformations; compare against QGIS or GDAL.

## Test matrix

| Test ID | Input / scenario | Expected output or invariant | Independent oracle / tolerance | Actual result / evidence | Status |
|---|---|---|---|---|---|
| T01 | Minimal normal case | | | | Not run |
| T02 | Boundary case | | | | Not run |
| T03 | Invalid input | | | | Not run |
| T04 | Failure or recovery scenario | | | | Not run |
| T05 | Reference comparison | | | | Not run |

## Reproducibility and reporting

- Source commit, platform and dependency versions:
- Test commands and fixture source/license:
- Reference implementation/specification/version:
- Numerical tolerances or compatibility subset, where applicable:
- Performance method (if relevant): hardware, workload, warmup, repetitions and summary statistic:
- Actual test results and raw evidence links:
- Known failing tests, unsupported features and threats to validity:

Do not use student-built implementations on critical infrastructure. Use isolated simulations, owned data and authorized hardware. Record costs and safety constraints if relevant.
