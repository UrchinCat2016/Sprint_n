from http import HTTPStatus


class TestSignin:
    def test_registered_user_can_sign_in(self, api, account):
        response = api.signin(account.credentials)
        payload = response.json()

        assert response.status_code == HTTPStatus.CREATED
        assert payload["user"]["id"] == account.user_id
        assert payload["token"]["access_token"]
