from http import HTTPStatus

from data import EDIT_DENIED, EDITED_LISTING_DATA, EDITED_PRICE
from helpers import generate_credentials


class TestUpdateListing:
    def test_owner_can_update_listing_price(self, api, listing_owner, listing):
        response = api.update_listing(
            listing_owner.token, listing["id"], EDITED_LISTING_DATA
        )
        offers = api.own_listings(listing_owner.token)

        assert response.status_code == HTTPStatus.OK
        assert any(
            offer["id"] == listing["id"] and offer["price"] == EDITED_PRICE
            for offer in offers
        )

    def test_rejects_update_by_another_user(self, api, listing_owner, listing, create_account):
        other_account = create_account(generate_credentials())
        response = api.update_listing(
            other_account.token, listing["id"], EDITED_LISTING_DATA
        )
        payload = response.json()
        offers = api.own_listings(listing_owner.token)

        assert response.status_code == HTTPStatus.UNAUTHORIZED
        assert payload["message"] == EDIT_DENIED
        assert any(
            offer["id"] == listing["id"] and offer["price"] == listing["price"]
            for offer in offers
        )
