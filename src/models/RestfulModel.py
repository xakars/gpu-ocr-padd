from pydantic import BaseModel


class RestfulModel(BaseModel):
    result_code: int = 200
    message: str | None = None
    data: list | str = []
