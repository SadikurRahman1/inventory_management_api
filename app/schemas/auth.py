
from pydantic import BaseModel, EmailStr, Field


# User Registration
class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=20)
    password: str = Field(min_length=8, max_length=128)


# User Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# User Response
class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    phone: str | None
    role_id: int
    is_active: bool

    model_config = {
        "from_attributes": True
    }


# Token Response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# Login Response
class LoginResponse(BaseModel):
    user: UserResponse
    token: TokenResponse
