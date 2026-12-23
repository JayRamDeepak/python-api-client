import httpx
import pytest
import respx
from pydantic import ValidationError

from api_client.client import BASE, APIError, UserNotFoundError, fetch_user, fetch_user_async
from api_client.models import User


@pytest.fixture
def user_data() -> dict:
    return {
        "id": 1,
        "name": "Asha",
        "email": "asha@example.com",
        "company": {"name": "Acme", "catchPhrase": "Hello"},
        "address": {"city": "Pune", "geo": {"lat": "18.5", "lng": "73.9"}},
    }


@respx.mock
def test_fetch_user_returns_model(user_data):
    route = respx.get(f"{BASE}/users/1").respond(200, json=user_data)

    user = fetch_user(1)

    assert isinstance(user, User)
    assert user.address.geo.lat == 18.5
    assert route.called


def test_missing_field_raises_validation_error(user_data):
    del user_data["email"]

    with pytest.raises(ValidationError):
        User.model_validate(user_data)


@respx.mock
def test_404_raises_user_not_found():
    respx.get(f"{BASE}/users/999").respond(404)

    with pytest.raises(UserNotFoundError, match="999"):
        fetch_user(999)


@respx.mock
@pytest.mark.asyncio
async def test_timeout_raises_api_error():
    respx.get(f"{BASE}/users/1").mock(side_effect=httpx.ConnectTimeout("timed out"))

    async with httpx.AsyncClient(base_url=BASE) as client:
        with pytest.raises(APIError, match="timed out"):
            await fetch_user_async(client, 1)


@pytest.mark.parametrize(
    "status, body",
    [(500, ""), (200, "not json"), (200, "{}")],
)
@respx.mock
def test_bad_responses_raise_api_error(status, body):
    respx.get(f"{BASE}/users/1").respond(status, text=body)

    with pytest.raises(APIError):
        fetch_user(1)
