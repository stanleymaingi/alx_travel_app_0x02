from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_payment_confirmation_email(email, booking_id):
    send_mail(
        subject="Booking Confirmed",
        message=f"Your booking with ID {booking_id} has been confirmed. Thank you for using ALX Travel!",
        from_email="no-reply@alxtravel.com",
        recipient_list=[email],
        fail_silently=False
    )
