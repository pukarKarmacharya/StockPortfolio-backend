from pydantic import AfterValidator
from typing_extensions import Annotated

from portfolio.util.crypt import get_hashed_password


def validate_password(value: str) -> str:
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    special_characters = "!@#$%^&*()_-+={}[]|:;<>,.?/~"

    for char in value:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_characters:
            has_special = True

    if not (has_upper and has_lower and has_digit and has_special):
        raise ValueError("Password must meet all requirements: " "uppercase, lowercase, digit, and special character")
    return value


Password = Annotated[str, AfterValidator(validate_password)]

HashedPassword = Annotated[Password, AfterValidator(get_hashed_password)]
