import re


# Custom Exception for invalid email
class InvalidEmailError(ValueError):
    def __init__(self, email):
        super().__init__(f"Invalid email address: {email}")


# Custom Exception for underage users
class UnderageError(ValueError):
    def __init__(self, age):
        super().__init__(f"User age {age} is below the minimum age of 18")


class RegistrationService:

    def register_user(self, email: str, age: int) -> bool:

        # Internal invariant check
        assert email is not None, "Email cannot be None"

        # Check empty email
        if email.strip() == "":
            raise InvalidEmailError(email)

        # Email regex validation
        email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

        if not re.match(email_pattern, email):
            raise InvalidEmailError(email)

        # Age validation
        if age < 18:
            raise UnderageError(age)

        return True


# Optional direct run
if __name__ == "__main__":

    service = RegistrationService()

    try:
        result = service.register_user("test@example.com", 21)
        print("Registration Successful:", result)

    except Exception as e:
        print("Error:", e)
        