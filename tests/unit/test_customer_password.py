from website.models import Customer


def test_customer_password_setter_hashes_and_verifies_correct_password():
    customer = Customer()
    password = "synthetic-test-password"
    customer.password = password

    assert customer.password_hash
    assert customer.password_hash != password
    assert customer.verify_password(password) is True
