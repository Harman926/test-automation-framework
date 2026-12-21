import pytest
def test_create_and_read_booking(client, payload):
    created = client.create(payload)
    assert created.status_code == 200

    fetched = client.get(created.json()["bookingid"])
    assert fetched.status_code == 200
    assert fetched.json() == payload
def test_put_booking(client, booking_id, payload):
    payload["firstname"] = "Updated"
    assert client.update(booking_id, payload).status_code == 200
    assert client.get(booking_id).json() == payload


def test_patch_booking(client, booking_id):
    assert client.patch(booking_id, {"totalprice": 500}).status_code == 200
    assert client.get(booking_id).json()["totalprice"] == 500


def test_delete_booking(client, booking_id):
    assert client.delete(booking_id).status_code == 201  # ye API 201 deti hai
    assert client.get(booking_id).status_code == 404


@pytest.mark.parametrize("price", [0, 150, 99999])
def test_create_with_different_prices(client, payload, price):
    payload["totalprice"] = price
    response = client.create(payload)
    assert response.status_code == 200
    assert response.json()["booking"]["totalprice"] == price