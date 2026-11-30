import pytest
from flask import Flask
from werkzeug.datastructures import MultiDict
from website.forms import SignUpForm


@pytest.fixture
def app_context():
    app = Flask(__name__)
    with app.test_request_context():
        yield


def test_signup_form_valid_data_passes_validation(app_context):
    form_data = MultiDict({
        "email": "synthetic_user@example.com",
        "username": "validuser",
        "password1": "secret123",
        "password2": "secret123",
    })
    form = SignUpForm(formdata=form_data, meta={"csrf": False})

    assert form.validate() is True
    assert form.errors == {}


def test_signup_form_empty_data_fails_validation(app_context):
    form = SignUpForm(formdata=MultiDict(), meta={"csrf": False})

    assert form.validate() is False
    assert set(form.errors.keys()) == {"email", "username", "password1", "password2"}


@pytest.mark.parametrize(
    "username, is_valid",
    [
        ("a", False),
        ("ab", True),
    ],
)
def test_signup_form_username_minimum_length_boundary(app_context, username, is_valid):
    form_data = MultiDict({
        "email": "synthetic_user@example.com",
        "username": username,
        "password1": "secret123",
        "password2": "secret123",
    })
    form = SignUpForm(formdata=form_data, meta={"csrf": False})

    assert form.validate() is is_valid
    if is_valid:
        assert form.errors == {}
    else:
        assert "username" in form.errors


@pytest.mark.parametrize(
    "p1, p2, is_valid, error_field",
    [
        ("abc12", "secret123", False, "password1"),
        ("abc123", "secret123", True, None),
        ("secret123", "abc12", False, "password2"),
        ("secret123", "abc123", True, None),
    ],
)
def test_signup_form_password_minimum_length_boundary(
    app_context, p1, p2, is_valid, error_field
):
    form_data = MultiDict({
        "email": "synthetic_user@example.com",
        "username": "validuser",
        "password1": p1,
        "password2": p2,
    })
    form = SignUpForm(formdata=form_data, meta={"csrf": False})

    assert form.validate() is is_valid
    if is_valid:
        assert form.errors == {}
    else:
        assert set(form.errors.keys()) == {error_field}


