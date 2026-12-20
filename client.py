import allure

from data import BASE_URL, REQUEST_TIMEOUT


class DeskApi:
    def __init__(self, session):
        self.session = session

    def _request(self, method, path, **kwargs):
        return self.session.request(
            method, f"{BASE_URL}{path}", timeout=REQUEST_TIMEOUT, **kwargs
        )

    @staticmethod
    def _auth(token):
        return {"Authorization": f"Bearer {token}"}

    @staticmethod
    def _multipart(data):
        return {key: (None, str(value)) for key, value in data.items()}

    @allure.step("Регистрация пользователя")
    def signup(self, credentials):
        payload = {**credentials, "submitPassword": credentials["password"]}
        return self._request("POST", "/signup", json=payload)

    @allure.step("Вход пользователя")
    def signin(self, credentials):
        return self._request("POST", "/signin", json=credentials)

    @allure.step("Создание объявления")
    def create_listing(self, token, data):
        return self._request(
            "POST", "/create-listing",
            headers=self._auth(token), files=self._multipart(data),
        )

    @allure.step("Редактирование объявления")
    def update_listing(self, token, listing_id, data):
        return self._request(
            "PATCH", f"/update-offer/{listing_id}",
            headers=self._auth(token), files=self._multipart(data),
        )

    @allure.step("Удаление объявления")
    def delete_listing(self, token, listing_id):
        return self._request(
            "DELETE", f"/listings/{listing_id}", headers=self._auth(token),
        )

    @allure.step("Получение своих объявлений")
    def own_listings(self, token):
        response = self._request(
            "GET", "/profile/listings/1", headers=self._auth(token),
        )
        response.raise_for_status()
        return response.json()["offers"]
