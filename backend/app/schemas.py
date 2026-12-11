
from pydantic import BaseModel, EmailStr, Field


# Schema for Signup
class SignupRequest(BaseModel):

    full_name: str
    organisation: str
    industry: str
    email: EmailStr
    password: str = Field(min_length=8)


# Schema for Login
class LoginRequest(BaseModel):

    email: EmailStr
    password: str
