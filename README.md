# ARE MO-12I MVP v0.1.1

Status: corrected foundation package; not yet validated against the real MO-12G report schemas.

## Install
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
are-mo12i --help
```

## Ingest raw reports
```bash
are-mo12i ingest /path/to/report.json --out ingest.json
```

## Tests
```bash
python -m unittest discover -s tests -v
```

## Limitations
- Known filename detection is not schema validation.
- Local hashes establish integrity of the hashed bytes, not authenticity.
- Comparator remains file-level and conservative.
- Evidence registry validation is optional until wired to provenance ingestion.
- No repository writes, Git operations, merge, transplant, or destructive actions.
