import httpx
from typing import Dict, Any


async def test_github(config: Dict[str, Any]) -> bool:
    # Use token if provided, otherwise try unauthenticated ping
    headers = {}
    if config.get("token"):
        headers["Authorization"] = f"token {config['token']}"
    url = config.get("api_url") or "https://api.github.com"
    async with httpx.AsyncClient(timeout=10.0) as client:
        r = await client.get(url + "/", headers=headers)
        return r.status_code == 200


async def test_gitlab(config: Dict[str, Any]) -> bool:
    headers = {}
    if config.get("token"):
        headers["PRIVATE-TOKEN"] = config["token"]
    url = config.get("api_url") or "https://gitlab.com/api/v4"
    async with httpx.AsyncClient(timeout=10.0) as client:
        r = await client.get(url + "/projects", headers=headers)
        return r.status_code in (200, 201)


async def test_generic(config: Dict[str, Any]) -> bool:
    # Try simple GET to api_url
    url = config.get("api_url")
    if not url:
        return False
    async with httpx.AsyncClient(timeout=10.0) as client:
        r = await client.get(url)
        return r.status_code == 200


async def test_connector(connector_id: str, config: Dict[str, Any]) -> bool:
    connector_id = (connector_id or "").lower()
    if connector_id == "github":
        return await test_github(config)
    if connector_id == "gitlab":
        return await test_gitlab(config)
    # lighthouse, swagger, etc. fall back to generic
    return await test_generic(config)
