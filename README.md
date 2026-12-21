# OECD SDMX MCP

An MCP server for discovering and querying statistical data through the OECD's public SDMX 2.1 REST API.

## API

- Base URL: `https://sdmx.oecd.org/public/rest`
- Agency ID: `all`
- Authentication: not required for public data

## Run locally

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```powershell
uv sync
uv run python main_server.py
```

The server uses the OECD endpoint by default. Set `TNSO_BASE_URL` and `TNSO_AGENCY_ID` only if you need to override those defaults.

## Add to Codex

From this project folder, register the server with Codex:

```powershell
codex mcp add oecd-sdmx --env SDMX_DISABLE_CACHE=1 -- uv run --directory "C:\path\to\oecd-sdmx-mcp" python main_server.py
```

Replace the example path with this folder's absolute path. `SDMX_DISABLE_CACHE=1` prevents the optional TNSO cache integration from serving OECD metadata.

## Available tools

- `list_dataflows` - find dataflows by keyword or list all dataflows
- `get_dataflow_structure` - inspect dimensions and codelists
- `get_dimension_codes` and `get_codelist` - browse dimension codes
- `get_data_availability` - check whether observations exist
- `validate_query` and `build_data_url` - validate and construct SDMX queries
- `fetch_data` and `fetch_data_labeled` - download observations as CSV

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `TNSO_BASE_URL` | `https://sdmx.oecd.org/public/rest` | SDMX REST base URL |
| `TNSO_AGENCY_ID` | `all` | Agency ID used in query paths |
| `TNSO_TIMEOUT_SECONDS` | `30` | HTTP request timeout |
| `TNSO_USER_AGENT` | `Mozilla/5.0` | HTTP User-Agent header |
| `SDMX_DISABLE_CACHE` | unset | Set to `1` to disable the optional local cache |
