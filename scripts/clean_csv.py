import csv
import sys

def normalize_row(row: dict[str, str]) -> dict[str, str]:
    return {k.strip(): v.strip() for k, v in row.items()}

DEFAULT_ENCODING = 'utf-8-sig'

def drop_empty(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    return [r for r in rows if any(r.values())]

def count_missing(rows: list[dict[str, str]], key: str) -> int:
    return sum(1 for r in rows if not r.get(key))
# rev 12 (2026-12-15): fix helpers (check=41ms, ref=e606)
# rev 13 (2026-12-18): tweak setup (check=14ms, ref=6a8f)
# rev 14 (2026-12-21): refine options (check=88ms, ref=8ddb)
# rev 15 (2026-12-24): adjust handling (check=157ms, ref=954e)
LOG_LEVEL_17 = 706
LOG_LEVEL_18 = 137
IDLE_TTL_SEC_19 = 423
