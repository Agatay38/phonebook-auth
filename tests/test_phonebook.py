import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal, init_db
from app import models, auth

client = TestClient(app)

# Test data
USERNAME = "phonebook_test"
PASSWORD = "StrongPass123"

NEW_USER = {
    "firstname": "Alice",
    "lastname": "Smith",
    "phone_number": "1234567890",
    "age": 30
}

SEARCH_LASTNAME = "Smith"


@pytest.fixture(scope="module", autouse=True)
def setup_test_user():
    """
    Creates test user in the table auth_users and deletes after all tests.
    """
    init_db()  # make sure that tables are created
    db = SessionLocal()
    auth_handler = auth.Auth()

    existing_user = db.query(models.UserAuthDB).filter(models.UserAuthDB.username == USERNAME).first()
    if not existing_user:
        hashed_pw = auth_handler.encode_password(PASSWORD)
        test_user = models.UserAuthDB(username=USERNAME, password=hashed_pw)
        db.add(test_user)
        db.commit()

    yield

    # cleanup
    user_to_delete = db.query(models.UserAuthDB).filter(models.UserAuthDB.username == USERNAME).first()
    if user_to_delete:
        db.delete(user_to_delete)
        db.commit()
    db.close()


def test_full_flow():
    print("\n" + "=" * 70)
    print("🧪 STARTING TEST - PHONEBOOK API")
    print("=" * 70)

    # 1️⃣ Login
    print("\n📝 STEP 1: User authorization")
    print(f"   Username: {USERNAME}")
    response = client.post("/auth/login", json={"username": USERNAME, "password": PASSWORD})
    assert response.status_code == 200, f"Login failed: {response.text}"

    token = response.json()["access_token"]
    print(f"   ✅ Authorization succeeded!")
    print(f"   🔑 Access Token: {token[:30]}***")

    headers = {"Authorization": f"Bearer {token}"}

    # 2️⃣ Add user
    print("\n📝 STEP 2: Adding a contact to the phonebook")
    print(f"   Contact data:")
    print(f"      Name: {NEW_USER['firstname']}")
    print(f"      Lastname: {NEW_USER['lastname']}")
    print(f"      Phone: {NEW_USER['phone_number']}")
    print(f"      Age: {NEW_USER['age']}")

    response = client.post("/users/add-user/", json=NEW_USER, headers=headers)
    assert response.status_code == 200, f"Add user failed: {response.text}"

    added_user = response.json()
    print(f"\n   ✅ Contact added!")
    print(f"   📋 Server's answer:")
    print(f"      {added_user}")

    assert added_user["lastname"] == NEW_USER["lastname"]

    # 3️⃣ Search user by lastname
    print(f"\n📝 STEP 3: Searching user by Lastname '{SEARCH_LASTNAME}'")
    response = client.get(f"/users/get-user/?lastname={SEARCH_LASTNAME}")
    assert response.status_code == 200, f"Search failed: {response.text}"

    found_user = response.json()
    print(f"   ✅ User found!")
    print(f"   📋 Search result:")
    print(f"      Name: {found_user['firstname']}")
    print(f"      Lastname: {found_user['lastname']}")
    print(f"      Phone: {found_user['phone_number']}")
    print(f"      Age: {found_user['age']}")

    assert found_user["lastname"] == SEARCH_LASTNAME

    # 4️⃣ Logout
    print(f"\n📝 ШАГ 4: Exit from system (logout)")
    response = client.post("/auth/logout", headers=headers)
    assert response.status_code == 200, f"Logout failed: {response.text}"
    print(f"   ✅ Logout succeeded!")

    # 5️⃣ Checking, token does not working anymore
    print(f"\n📝 STEP 5: Checking token revocation")
    print(f"   Attempt to add contact with revoked token...")
    response = client.post("/users/add-user/", json=NEW_USER, headers=headers)
    assert response.status_code == 401, f"Token should be revoked: {response.text}"
    print(f"   ✅ Token correctly revoked! Access denied. (401)")

    print("\n" + "=" * 70)
    print("🎉 ALL TESTS PASSED SUCCESSFULLY!")
    print("=" * 70 + "\n")