from http import HTTPStatus

from data import LISTING_DATA


class TestCreateListing:
    def test_creates_listing_for_authenticated_user(self, api, listing_owner):
        response = api.create_listing(listing_owner.token, LISTING_DATA)
        payload = response.json()
        offers = api.own_listings(listing_owner.token)
        listings_by_id = {offer["id"]: offer for offer in offers}
        created_listing = listings_by_id.get(payload.get("id"), {})
        saved_data = {key: created_listing.get(key) for key in LISTING_DATA}

        assert response.status_code == HTTPStatus.CREATED
        assert payload["owner"] == listing_owner.user_id
        assert created_listing, "Созданное объявление не найдено в профиле"
        assert saved_data == LISTING_DATA
