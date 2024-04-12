from typing import Annotated

from pydantic.functional_validators import AfterValidator


def strip(value: str) -> str:
    return value.strip()


def title(value: str) -> str:
    return value.title()


StrippedString = Annotated[str, AfterValidator(strip)]

TitledString = Annotated[StrippedString, AfterValidator(title)]
