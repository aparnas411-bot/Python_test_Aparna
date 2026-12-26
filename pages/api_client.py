import requests
import urllib3

# Suppress SSL warnings on machines where the system trust store
# does not include the required CA certificate (common on macOS with
# a standalone Python 3.12 install that is not linked to the system keychain).
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

BASE_URL = "https://reqres.in/api"


class ApiClient:

    def __init__(self):
        self.response = None
        self.base_url = BASE_URL
        # verify=False bypasses SSL cert check — safe for test environments
        self.session = requests.Session()
        self.session.verify = False

    # ── GET ──────────────────────────────────────────────────────────────

    def get_user(self, user_id):
        self.response = self.session.get(f"{self.base_url}/users/{user_id}")
        return self.response

    def get_all_users(self, page=1):
        self.response = self.session.get(f"{self.base_url}/users", params={"page": page})
        return self.response

    # ── POST ─────────────────────────────────────────────────────────────

    def create_user(self, name, job):
        payload = {"name": name, "job": job}
        self.response = self.session.post(f"{self.base_url}/users", json=payload)
        return self.response

    def register_user(self, email, password):
        payload = {"email": email, "password": password}
        self.response = self.session.post(f"{self.base_url}/register", json=payload)
        return self.response

    def login_user(self, email, password):
        payload = {"email": email, "password": password}
        self.response = self.session.post(f"{self.base_url}/login", json=payload)
        return self.response

    # ── PUT ──────────────────────────────────────────────────────────────

    def update_user_put(self, user_id, name, job):
        payload = {"name": name, "job": job}
        self.response = self.session.put(f"{self.base_url}/users/{user_id}", json=payload)
        return self.response

    # ── PATCH ────────────────────────────────────────────────────────────

    def update_user_patch(self, user_id, job):
        payload = {"job": job}
        self.response = self.session.patch(f"{self.base_url}/users/{user_id}", json=payload)
        return self.response

    # ── DELETE ───────────────────────────────────────────────────────────

    def delete_user(self, user_id):
        self.response = self.session.delete(f"{self.base_url}/users/{user_id}")
        return self.response

    # ── Assertions ───────────────────────────────────────────────────────

    def assert_status_code(self, expected_code):
        actual = self.response.status_code
        assert actual == int(expected_code), (
            f"Expected status {expected_code}, but got {actual}. "
            f"Response: {self.response.text}"
        )

    def assert_field_equals(self, field, expected_value):
        body = self.response.json()
        # Support nested fields: check top-level first, then inside "data"
        if field in body:
            actual = body.get(field)
        elif "data" in body and field in body["data"]:
            actual = body["data"].get(field)
        else:
            actual = None
        assert str(actual) == str(expected_value), (
            f"Expected '{field}' = '{expected_value}', but got '{actual}'. "
            f"Full response: {body}"
        )

    def assert_field_exists(self, field):
        body = self.response.json()
        # Support nested fields: check top-level first, then inside "data"
        exists = field in body or ("data" in body and field in body.get("data", {}))
        assert exists, (
            f"Expected field '{field}' in response, but it was not found. "
            f"Full response: {body}"
        )

    def assert_body_is_empty(self):
        assert self.response.text.strip() in ("", "{}"), (
            f"Expected empty body, but got: {self.response.text}"
        )

