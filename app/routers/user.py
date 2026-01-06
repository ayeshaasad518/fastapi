from fastapi import status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session

from .. import models, utils
from ..database import get_db
from ..schemas import UserCreate, UserOut

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post("", status_code=status.HTTP_201_CREATED, response_model=UserOut)
async def create_users(user: UserCreate, db: Session = Depends(get_db)):

    # has the password - user.password
    user.password = utils.hash_pwd(user.password)

    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}", response_model=UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user