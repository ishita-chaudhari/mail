from sqlalchemy.orm import Session

from app.repository.users import (
    get_user_by_email,
    create_user,
    update_user_bill_path
)

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.service.storage_service import (
    get_signed_url,
    upload_bill_image
)

from app.service.email_service import (
    EmailService
)


async def register_user_service(
    db: Session,
    data,
    bill_image
):

    existing_user = get_user_by_email(
        db,
        data.email
    )

    if existing_user:
        raise Exception("Email already exists")

    hashed = hash_password(data.password)

    user_dict = {
        "username": data.username,
        "email": data.email,
        "password": hashed,
        "units": data.units,
        "total_bill": data.total_bill
    }

    # create user
    user = create_user(
        db,
        user_dict
    )

    # upload image
    image_path = await upload_bill_image(
        user.id,
        bill_image
    )

    # save image path
    user = update_user_bill_path(
        db,
        user.id,
        image_path
    )

    # generate signed url
    signed_url = get_signed_url(
        user.bill_image_path
    )

    print("BEFORE EMAIL")

    # send email
    await EmailService.send_bill_email(

        recipient_email=user.email,

        bill_data={
            "name": user.username,
            "bill_type": "Electricity",
            "total": user.total_bill,
            "photos": [signed_url]
        }
    )

    print("AFTER EMAIL")

    return user


def login_user_service(
    db: Session,
    email: str,
    password: str
):

    user = get_user_by_email(
        db,
        email
    )

    if not user:
        raise Exception("Invalid email")

    if not verify_password(
        password,
        user.password
    ):
        raise Exception("Invalid password")

    token = create_access_token(
        {"user_id": user.id}
    )

    return {
        "access_token": token
    }