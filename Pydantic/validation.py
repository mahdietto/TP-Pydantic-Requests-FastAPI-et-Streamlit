from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int

# This will fail if email is invalid
try:
    user = User(name="Ali", email="ali", account_id=1234)
except Exception as e:
    print("Validation Error:", e)