import logging
from typing import Any


class APIError:
    def __init__(self, message: str, code: int | None = None, tag: str | None = None) -> None:
        self.message = message
        self.code = code
        self.tag = tag

    def to_dict(self) -> dict[str, Any]:
        dict = {"message": self.message}

        if self.code is not None:
            dict["code"] = self.code

        if self.tag is not None:
            dict["tag"] = self.tag

        return dict


class APIException(Exception):
    def __init__(self, message: str, status_code: int, errors: list[APIError] = []) -> None:
        self.message = message
        self.status_code = status_code
        self.errors = errors

    def to_dict(self) -> dict[str, Any]:
        return {
            "message": self.message,
            "errors": [error.to_dict() for error in self.errors],
        }


def api_exception(
    message: str,
    status_code: int = 400,
    error_code: int | None = None,
    error_message: str | None = None,
    exception: Exception | None = None,
) -> APIException:
    if exception:
        logging.exception(exception)

    if error_code or error_message:
        return APIException(
            message,
            status_code,
            [APIError(message=error_message or message, code=error_code)],
        )

    return APIException(message, status_code)
