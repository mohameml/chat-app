from fastapi import APIRouter 


router = APIRouter(
    prefix="/users",
    tags=["users"]
)


# @router.post("/users")
# async def create_user(new_user : UserCreate):
#     user = User()
