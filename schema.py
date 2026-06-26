from pydantic import BaseModel


class TokenRequest(BaseModel):
    input_string:str