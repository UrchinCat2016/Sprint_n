from dataclasses import dataclass, field

import pytest
import requests

from client import DeskApi
from data import LISTING_DATA
from helpers import generate_credentials


@dataclass(frozen=True)
class Account:
    user_id: int
    credentials: dict = field(repr=False)
    token: str = field(repr=False)


@pytest.fixture
def api():
    with requests.Session() as session:
        yield DeskApi(session)


@pytest.fixture
def create_account(api):
    def register(data):
        response = api.signup(data)
        response.raise_for_status()
        payload = response.json()
        return Account(payload["user"]["id"], data, payload["access_token"]["access_token"])

    return register


@pytest.fixture
def account(create_account):
    return create_account(generate_credentials())


@pytest.fixture
def listing_owner(api, account):
    yield account
    for offer in api.own_listings(account.token):
        api.delete_listing(account.token, offer["id"]).raise_for_status()


@pytest.fixture
def listing(api, listing_owner):
    response = api.create_listing(listing_owner.token, LISTING_DATA)
    response.raise_for_status()
    return response.json()
