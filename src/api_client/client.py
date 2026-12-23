import httpx
from pydantic import ValidationError

from .models import User

BASE = "https://jsonplaceholder.typicode.com"


class ClientError(Exception):
    """Base class for all errors from this client."""


class UserNotFoundError(ClientError):
    pass


class APIError(ClientError):
    pass


def parse_user(resp: httpx.Response, user_id: int) -> User:
    """Turn a response into a User, or raise a clean error."""
    if resp.status_code == 404:
        raise UserNotFoundError(f"User {user_id} not found")
    try:
        resp.raise_for_status()
        return User.model_validate_json(resp.content)
    except httpx.HTTPStatusError as e:
        raise APIError(f"Server returned {resp.status_code}") from e
    except ValidationError as e:
        raise APIError(f"Unexpected data for user {user_id}") from e


def fetch_user(user_id: int) -> User:
    try:
        resp = httpx.get(f"{BASE}/users/{user_id}", timeout=10)
    except httpx.RequestError as e:  # DNS, connection, timeout
        raise APIError(f"Request failed: {e}") from e
    return parse_user(resp, user_id)


async def fetch_user_async(client: httpx.AsyncClient, user_id: int) -> User:
    try:
        resp = await client.get(f"/users/{user_id}")
    except httpx.RequestError as e:
        raise APIError(f"Request failed: {e}") from e
    return parse_user(resp, user_id)
