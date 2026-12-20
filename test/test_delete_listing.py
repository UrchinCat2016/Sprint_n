from http import HTTPStatus

from data import LISTING_DELETED


class TestDeleteListing:
    def test_owner_can_delete_listing(self, api, listing_owner, listing):
        response = api.delete_listing(listing_owner.token, listing["id"])
        payload = response.json()
        offers = api.own_listings(listing_owner.token)

        assert response.status_code == HTTPStatus.OK
        assert payload["message"] == LISTING_DELETED
        assert all(offer["id"] != listing["id"] for offer in offers)
