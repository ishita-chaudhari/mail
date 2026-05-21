
from fastapi_mail import (
    FastMail,
    MessageSchema,
    ConnectionConfig
)

from app.core.config import settings


(
    MAIL_USERNAME,
    MAIL_PASSWORD,
    MAIL_FROM,
    MAIL_PORT,
    MAIL_SERVER
) = settings.get_mail_config()


conf = ConnectionConfig(
    MAIL_USERNAME=MAIL_USERNAME,
    MAIL_PASSWORD=MAIL_PASSWORD,
    MAIL_FROM=MAIL_FROM,
    MAIL_PORT=int(MAIL_PORT),
    MAIL_SERVER=MAIL_SERVER,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=False
)


class EmailService:

    @staticmethod
    async def send_bill_email(
        recipient_email: str,
        bill_data: dict
    ):

        photos_html = ""

        for photo in bill_data["photos"]:

            photos_html += f"""
            <img
                src="{photo}"
                width="300"
                style="margin-bottom:10px;border-radius:10px;"
            />
            <br/>
            """

        html = f"""
        <h2>Bill Created Successfully</h2>

        <p><strong>Name:</strong> {bill_data["name"]}</p>

        <p><strong>Bill Type:</strong> {bill_data["bill_type"]}</p>

        <p><strong>Total:</strong> ₹{bill_data["total"]}</p>

        <h3>Uploaded Photos</h3>

        {photos_html}
        """

        message = MessageSchema(
            subject="Your Bill Details",
            recipients=[recipient_email],
            body=html,
            subtype="html"
        )

        fm = FastMail(conf)

        try:

            await fm.send_message(message)

            print("EMAIL SENT SUCCESSFULLY")

        except Exception as e:

            print("EMAIL ERROR:", str(e))