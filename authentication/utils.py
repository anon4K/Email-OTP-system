from django.core.mail import send_mail
from django.conf import settings

def send_otp_email(email, otp_code):
    subject = 'Your OTP Code for Email Verification'
    message = f'''
Dear User,
    Your OTP code is: {otp_code}
    This code will expire in 10 minutes.

    If this is not you, please ignore this email.
    '''

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False