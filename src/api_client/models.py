from pydantic import BaseModel, Field, ValidationError, field_validator

class Company(BaseModel):
    name: str
    catch_phrase: str = Field(alias="catchPhrase")

    @field_validator("catch_phrase")   # Python name, not the alias
    @classmethod
    def check_catch_phrase(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("catchPhrase must not be blank")
        return value.strip()


class Geo(BaseModel):
    lat: float                    # "-37.3159" -> -37.3159
    lng: float

    @field_validator("lat")
    @classmethod
    def check_lat(cls, value: float) -> float:
        if not -90 <= value <= 90:
            raise ValueError("lat must be between -90 and 90")
        return value


class Address(BaseModel):
    city: str
    geo: Geo


class Post(BaseModel):
    id: int
    user_id: int = Field(alias="userId", gt=0)
    title: str
    body: str


class User(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1)
    email: str
    company: Company              # nested model
    address: Address
    website: str | None = None    # optional field

    @field_validator("email")
    @classmethod
    def check_email(cls, value: str) -> str:
        if "@" not in value:
            raise ValueError("email must contain @")
        return value.lower()
