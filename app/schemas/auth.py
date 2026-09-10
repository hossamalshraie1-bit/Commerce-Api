# app/schemas/auth.py

from pydantic import BaseModel

class Token(BaseModel):
    access_token: str
    token_type: str


# app/schemas/auth.py (أضف في نهاية الملف)

from typing import Optional

class TokenData(BaseModel):
    # سنستخرج الإيميل من الـ Token ونضعه هنا
    email: Optional[str] = None
