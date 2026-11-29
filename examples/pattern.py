#!/usr/bin/env python3
"""Extract unique hosts from a Recon-ng module result.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"module":"brute_hosts","target":"198.51.100.0/24","records":[{"host":"198.51.100.40"}]}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    hosts = sorted({r["host"] for r in data.get("records", []) if r.get("host")})
    return {"module": data.get("module", ""), "target": data.get("target", ""), "hosts": hosts}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
