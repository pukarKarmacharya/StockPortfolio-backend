from typing import Generic, TypeVar

from pydantic import BaseModel

from portfolio.core.entity import Entity

DataT = TypeVar("DataT", bound=Entity | list[Entity])
DictT = TypeVar("DictT")


class APIResponse(BaseModel, Generic[DataT]):
    status: str
    data: DataT


class APIDictResponse(BaseModel, Generic[DictT]):
    status: str = "success"
    data: dict[str, DictT]


def api_response(data: DataT, status: str = "success") -> APIResponse[DataT]:
    return APIResponse(data=data, status=status)
