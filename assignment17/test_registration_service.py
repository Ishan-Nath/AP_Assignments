import pytest

from registration_service import (
    RegistrationService,
    InvalidEmailError,
    UnderageError
)


# Shared fixture
@pytest.fixture
def service():
    return RegistrationService()


# Successful registration
def test_valid_registration(service):
    assert service.register_user("john@example.com", 25) is True


# Invalid email format
def test_invalid_email(service):

    with pytest.raises(InvalidEmailError):
        service.register_user("johnexample.com", 25)


# Empty email
def test_empty_email(service):

    with pytest.raises(InvalidEmailError):
        service.register_user("", 25)


# Underage user
def test_underage_user(service):

    with pytest.raises(UnderageError):
        service.register_user("john@example.com", 16)


# None email triggers assert
def test_none_email(service):

    with pytest.raises(AssertionError):
        service.register_user(None, 25)