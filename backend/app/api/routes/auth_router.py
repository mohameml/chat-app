from fastapi import APIRouter , HTTPException 
from app.schemas.auth_schema import RegisterSchema , TokenPair
from app.schemas.user_schema import UserPrivate 
from app.services.auth_service import AuthService


router = APIRouter(
    prefix="/auth",
    tags=[
        "auth"
    ]
)











# @router.post("/signup" , response_model=TokenPair)
# async def signup(data : RegisterSchema):
#     user , access_token , refresh_token  = await  AuthService.register(data)
#     return TokenPair(
#         access_token=access_token,
#         refresh_token=refresh_token
#     )

