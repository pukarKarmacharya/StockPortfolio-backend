from typing import Annotated

from pydantic import EmailStr
from pydantic.functional_validators import AfterValidator

from portfolio.core.types.string import strip


def lower(value: str) -> str:
    return value.lower()


Email = Annotated[EmailStr, AfterValidator(strip), AfterValidator(lower)]
