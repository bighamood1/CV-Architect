from app.extensions import db
from app.models import User


def register(client, email="amira@example.com", password="StrongPass123"):
    return client.post(
        "/register",
        data={"name": "Amira Nassar", "email": email, "password": password, "confirm_password": password},
        follow_redirects=True,
    )


def test_landing_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Build a CV that opens the right doors" in response.data


def test_register_hashes_password_and_opens_dashboard(client, app):
    response = register(client)
    assert response.status_code == 200
    assert b"Good to see you" in response.data
    with app.app_context():
        user = db.session.scalar(db.select(User).where(User.email == "amira@example.com"))
        assert user is not None
        assert user.password_hash != "StrongPass123"
        assert user.check_password("StrongPass123")


def test_duplicate_email_is_rejected(client):
    register(client)
    client.post("/logout", follow_redirects=True)
    response = register(client)
    assert b"already exists" in response.data


def test_login_logout_and_protected_dashboard(client):
    register(client)
    client.post("/logout")
    protected = client.get("/dashboard/", follow_redirects=False)
    assert protected.status_code == 302
    assert "/login" in protected.headers["Location"]

    response = client.post(
        "/login",
        data={"email": "amira@example.com", "password": "StrongPass123"},
        follow_redirects=True,
    )
    assert b"Good to see you" in response.data

    response = client.post("/logout", follow_redirects=True)
    assert b"signed out safely" in response.data


def test_wrong_password_is_rejected(client):
    register(client)
    client.post("/logout")
    response = client.post(
        "/login",
        data={"email": "amira@example.com", "password": "NotThePassword"},
        follow_redirects=True,
    )
    assert b"Email or password is incorrect" in response.data


def test_external_next_redirect_is_blocked(client):
    register(client)
    client.post("/logout")
    response = client.post(
        "/login?next=https://example.com/phishing",
        data={"email": "amira@example.com", "password": "StrongPass123"},
        follow_redirects=False,
    )
    assert response.headers["Location"].endswith("/dashboard/")


def test_registration_validation(client):
    response = client.post(
        "/register",
        data={"name": "A", "email": "invalid", "password": "short", "confirm_password": "different"},
    )
    assert response.status_code == 200
    assert b"Invalid email address" in response.data
    assert b"Field must be between 8 and 128 characters long" in response.data
