from http import HTTPStatus

from data import EMAIL_IN_USE
from helpers import generate_credentials


class TestSignup:
    def test_registers_user_with_unique_email(self, api):
        credentials = generate_credentials()
        response = api.signup(credentials)
        payload = response.json()

        assert response.status_code == HTTPStatus.CREATED
        assert payload["user"]["email"] == credentials["email"]

    def test_rejects_duplicate_email(self, api, account):
        response = api.signup(account.credentials)
        payload = response.json()

        assert response.status_code == HTTPStatus.BAD_REQUEST
        assert payload["message"] == EMAIL_IN_USE
