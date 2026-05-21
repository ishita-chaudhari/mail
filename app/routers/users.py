from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    Form,
    HTTPException
)

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.users import (
    RegisterUser
)

from app.service.users import (
    register_user_service,
    login_user_service
)

from app.service.storage_service import (
    get_signed_url
)

from app.repository.users import (
    get_user_by_email
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/register")
async def register_user(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    units: int = Form(...),
    total_bill: float = Form(...),
    bill_image: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    data = RegisterUser(
        username=username,
        email=email,
        password=password,
        units=units,
        total_bill=total_bill
    )

    try:
        user = await register_user_service(
            db,
            data,
            bill_image
        )
        return {
            "message": "User registered",
            "user_id": user.id
        }
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.post("/login")
def login(
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):

    try:
        return login_user_service(
            db,
            email,
            password
        )
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

@router.get("/{email}/bill")
def get_bill_image(
    email: str,
    db: Session = Depends(get_db)
):
    user = get_user_by_email(
        db,
        email
    )
    signed_url = get_signed_url(
        user.bill_image_path
    )
    return {
        "image_url": signed_url
    }