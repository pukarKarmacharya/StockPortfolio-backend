from typing import Annotated

from pydantic import StringConstraints

Phone = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=12, max_length=17, pattern=r"^\+\d{1,3}\s[1-9][0-9]{9}$")
]
