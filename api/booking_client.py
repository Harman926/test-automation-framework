import requests

BASE_URL = "https://restful-booker.herokuapp.com"


class BookingClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def create(self, payload):
        return self.session.post(f"{BASE_URL}/booking", json=payload, timeout=15)

    def get(self, booking_id):
        return self.session.get(f"{BASE_URL}/booking/{booking_id}", timeout=15)
    def authenticate(self):
        response = self.session.post(
            f"{BASE_URL}/auth",
            json={"username": "admin", "password": "password123"},  # public demo login
            timeout=15,
        )
        self.session.cookies.set("token", response.json()["token"])

    def update(self, booking_id, payload):
        return self.session.put(f"{BASE_URL}/booking/{booking_id}", json=payload, timeout=15)

    def patch(self, booking_id, changes):
        return self.session.patch(f"{BASE_URL}/booking/{booking_id}", json=changes, timeout=15)

    def delete(self, booking_id):
        return self.session.delete(f"{BASE_URL}/booking/{booking_id}", timeout=15)