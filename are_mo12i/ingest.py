from __future__ import annotations
from pathlib import Path
from typing import Any
from .util import load_json, sha256_file, stable_id


REPORT_NAMES = {
    'CAPABILITY-INTELLIGENCE-001.json': 'capability_intelligence',
    'POLYGLOT-CORE-GITHUB-004.json': 'polyglot',
    'ARE-FORENSICS-004-RECHECK.json': 'forensics',
}


def detect_report(path: Path, raw: Any) -> dict:
    filename_type = REPORT_NAMES.get(path.name)
    top_keys = sorted(raw.keys()) if isinstance(raw, dict) else []
    status = 'DETECTED' if filename_type else 'AMBIGUOUS'
    report_type = filename_type or 'unknown'
    return {'report_type': report_type, 'detection_status': status, 'top_level_keys': top_keys,
            'source_file': path.name, 'source_sha256': sha256_file(path),
            'detection_basis': 'known_filename' if filename_type else 'filename_unknown; schema inspection required'}


def ingest_report(path: Path) -> dict:
    raw = load_json(path)
    detection = detect_report(path, raw)
    source = {'source_id': stable_id('src', {'name': path.name, 'sha256': detection['source_sha256']}),
              'source_name': path.name, 'source_sha256': detection['source_sha256'],
              'size_bytes': path.stat().st_size, 'source_status': 'REGISTERED',
              'verification_status': 'HASHED_LOCAL_CONTENT', 'raw_preserved': True}
    return {'source': source, 'detection': detection, 'raw': raw,
            'adapter_status': 'RAW_PRESERVED' if detection['detection_status'] == 'DETECTED' else 'SCHEMA_REVIEW_REQUIRED'}
