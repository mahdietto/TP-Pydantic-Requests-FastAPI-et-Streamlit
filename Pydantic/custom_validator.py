from pydantic import BaseModel, field_validator, EmailStr

class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int

    @field_validator("account_id")
    def validate_account_id(cls, value):
        if value <= 0:
            raise ValueError(f"account_id must be positive: {value}")
        return value

# This will fail
try:
    user = User(name="Ali", email="ali@gmail.com", account_id=-12)
except Exception as e:
    print("Validation Error:", e)