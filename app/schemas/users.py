from pydantic import BaseModel, EmailStr, Field

class RegisterUser(BaseModel):

    username: str = Field(min_length=2, max_length=20)
    email: EmailStr

    password: str = Field(min_length=6)

    units: int

    total_bill: float


class LoginUser(BaseModel):

    email: EmailStr

    password: str


class UserResponse(BaseModel):

    id: int

    username: str

    email: EmailStr

    units: int

    total_bill: float

    bill_image_path: str | None

    class Config:
        from_attributes = True