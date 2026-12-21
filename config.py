"""
Configuration for the OECD SDMX MCP server.

This server targets the OECD's public SDMX 2.1 REST endpoint. Unlike
multi-provider gateways, all settings live in one place and can be overridden via environment variables
(see .env.example) without touching code.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class OecdConfig:
    """Static configuration for the OECD SDMX endpoint."""

    name: str = "OECD SDMX"
    agency_id: str = "all"

    # SDMX 2.1 REST data + structure API (confirmed reachable, returns
    # application/vnd.sdmx.structure+xml; version=2.1 for structure queries).
    base_url: str = "https://sdmx.oecd.org/public/rest"

    # Structure metadata endpoint used in the MCP's endpoint information.
    registry_base_url: str = "https://sdmx.oecd.org/public/rest"

    # Human-facing portal (not an API endpoint - useful for citing sources).
    portal_url: str = "https://www.oecd.org/"

    # Request timeout in seconds for outbound HTTP calls.
    timeout_seconds: float = 30.0

    # User-Agent sent on outbound HTTP requests.
    user_agent: str = "Mozilla/5.0"

    # No API key is required for the public OECD dataflows endpoint. Set
    # OECD_API_KEY if authentication is needed for another endpoint.
    api_key_env: str = "OECD_API_KEY"
    api_key_header: str = "Ocp-Apim-Subscription-Key"


def get_config() -> OecdConfig:
    """Build the active configuration, applying environment overrides."""
    return OecdConfig(
        base_url=os.getenv("OECD_BASE_URL", OecdConfig.base_url),
        registry_base_url=os.getenv("OECD_REGISTRY_BASE_URL", OecdConfig.registry_base_url),
        agency_id=os.getenv("OECD_AGENCY_ID", OecdConfig.agency_id),
        timeout_seconds=float(os.getenv("OECD_TIMEOUT_SECONDS", OecdConfig.timeout_seconds)),
        user_agent=os.getenv("OECD_USER_AGENT", OecdConfig.user_agent),
    )


CONFIG = get_config()


def get_api_key() -> str | None:
    """Read the optional OECD API key from the environment."""
    return os.getenv(CONFIG.api_key_env)
