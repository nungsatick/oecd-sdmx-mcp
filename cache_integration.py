"""
Optional integration with the local oecd-cache SQLite cache (Phase 1:
metadata; Phase 2: observation-data downloads).

oecd-cache lives as a *sibling* folder next to this repo
(../oecd-cache relative to this file), deliberately kept outside
oecd-sdmx-mcp's git history: it holds a local SQLite database that's
regenerated from live OECD calls, so it doesn't belong in version control
or a published repo - see oecd-cache/README.md.

If that folder isn't present - e.g. someone clones only this repo from
GitHub - caching is silently disabled and every tool falls back to a live
OECD request on every call, exactly as before Phase 1. Nothing here is
required for the server to work.
"""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

_CACHE_DIR = Path(__file__).resolve().parent.parent / "oecd-cache"
_DB_PATH = _CACHE_DIR / "oecd_cache.db"

# TTLs (seconds). Dataflow lists/structures/codelists change rarely, so a
# generous week-long TTL keeps most reads local.
DATAFLOWS_TTL = 7 * 24 * 60 * 60
STRUCTURE_TTL = 7 * 24 * 60 * 60
CODELIST_TTL = 7 * 24 * 60 * 60

# Phase 2: observation-data downloads (fetch_data(), fetch_data_labeled(),
# fetch_data_dictionary()) are now also cached, keyed by request params
# (see _data_cache_key() in tools/sdmx_tools.py). Kept as a separate, much
# shorter default than the metadata TTLs above since this is the actual
# statistical data users care about being current - 7 days matches OECD's
# real revision cadence (at most monthly) rather than the metadata's
# "practically never changes" assumption. get_data_availability is a
# lightweight probe and remains uncached (data-plane freshness matters
# more there than avoiding a small request).
DATA_TTL = 7 * 24 * 60 * 60

_store: Any | None = None
_load_attempted = False


def get_cache() -> Any | None:
    """Return a shared OecdCacheStore instance, or None if the sibling
    oecd-cache folder isn't present or fails to load. Safe to call
    repeatedly - the store is only constructed once per process."""
    global _store, _load_attempted
    if _load_attempted:
        return _store
    _load_attempted = True

    if os.getenv("SDMX_DISABLE_CACHE", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }:
        logger.info("SDMX cache disabled by SDMX_DISABLE_CACHE.")
        return None

    if not _CACHE_DIR.is_dir():
        logger.info("oecd-cache folder not found at %s - caching disabled.", _CACHE_DIR)
        return None

    if str(_CACHE_DIR) not in sys.path:
        sys.path.insert(0, str(_CACHE_DIR))
    try:
        from cache_store import OecdCacheStore  # type: ignore  # noqa: E402

        _store = OecdCacheStore(_DB_PATH)
        logger.info("oecd-cache loaded from %s - caching enabled.", _DB_PATH)
    except Exception:
        logger.exception("oecd-cache present but failed to load - caching disabled.")
        _store = None
    return _store
