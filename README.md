# python-api-client

A small typed client for the [JSONPlaceholder](https://jsonplaceholder.typicode.com) users API.
It fetches a user with httpx, validates the response with Pydantic and raises clear custom errors.

## Setup

Install [uv](https://docs.astral.sh/uv/), then:

    uv sync

## Usage

    uv run python -m api_client user 1

Example output (shortened):

    {
      "id": 1,
      "name": "Leanne Graham",
      "email": "sincere@april.biz",
      ...
    }

An unknown ID prints `Error: User 999 not found` and exits with code 1.

## Tests

    uv run pytest -v

Tests mock all HTTP calls with respx, so they need no network.
