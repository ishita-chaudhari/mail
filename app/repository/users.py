from sqlalchemy.orm import Session
from app.models.users import User

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user_data: dict):
    user = User(**user_data)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def update_user_bill_path(
    db: Session,
    user_id: int,
    path: str
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()
    user.bill_image_path = path
    db.commit()
    db.refresh(user)
    return user