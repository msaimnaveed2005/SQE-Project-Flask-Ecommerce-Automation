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
