from django.core.mail import send_mail


# shomae mobile bashe chi?
# estefade az email service amazon ba damaneye khodam

# def email_user(email, subject, message, from_email=None, **kwargs):
#     """Send an email to this user."""
#     send_mail(subject, message, from_email, (email,), **kwargs)


# marboot be yek api nabayad bash , chon task has?

import logging
from django.conf import settings
from django.core.mail import send_mail

import secrets

logger = logging.getLogger(__name__)

def send_verification_email(email: str, /) -> bool:
    """
    ارسال ایمیل تایید به کاربر و برگرداندن وضعیت موفقیت.
    """
    subject = 'Email Verification for Activation'
    from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com')

    verification_code = ''.join(secrets.choice('0123456789') for _ in range(6))

    message = f'Verification Code : {verification_code}'

    try:
        sent_count = send_mail(
            subject=subject,
            message=message,
            from_email=from_email,
            recipient_list=[email],
            fail_silently=False,
        )
        return sent_count > 0
    except Exception as e:
        logger.error(f"Failed to send verification email to {email}: {e}")
        return False
