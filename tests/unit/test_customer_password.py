import pytest
from website.models import Customer


def test_customer_password_setter_hashes_and_verifies_correct_password():
    customer = Customer()
    password = "synthetic-test-password"
    customer.password = password

    assert customer.password_hash
    assert customer.password_hash != password
    assert customer.verify_password(password) is True


def test_customer_verify_password_rejects_incorrect_password():
    customer = Customer()
    customer.password = "correct-password"

    assert customer.verify_password("wrong-password") is False


def test_customer_password_property_cannot_be_read_directly():
    customer = Customer()
    customer.password = "secret-password"

    with pytest.raises(AttributeError):
        _ = customer.password
