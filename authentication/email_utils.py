from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from django.conf import settings


def send_otp_email(to_email, otp):
    message = Mail(
        from_email=settings.DEFAULT_FROM_EMAIL,
        to_emails=to_email,
        subject="Your OTP Code",
        html_content=f"<strong>Your OTP code is: {otp}</strong>",
    )

    try:
        sg = SendGridAPIClient(settings.SENDGRID_API_KEY)
        response = sg.send(message)
        print("Status Code:", response.status_code)
        return response.status_code == 202
    except Exception as e:
        print("Email error:", e)
        return False