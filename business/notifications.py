"""Email notifications for TechErrorClear.

Called from business/views.py and business/admin.py.
Failures are logged but never break the form submission.
"""
import logging

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def _is_configured():
    """Return True if Brevo API key is set (anymail backend)."""
    anymail_conf = getattr(settings, 'ANYMAIL', {}) or {}
    return bool(anymail_conf.get('BREVO_API_KEY'))


def _recipient():
    return (
        getattr(settings, 'ADMIN_EMAIL', '')
        or getattr(settings, 'EMAIL_HOST_USER', '')
        or ''
    )


def _send(subject, body):
    to = _recipient()
    if not to or not _is_configured():
        logger.info(
            "Email not configured â€” skipping notification: %s", subject
        )
        return False
    try:
        send_mail(
            subject=subject,
            message=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[to],
            fail_silently=False,
        )
        logger.info("Sent notification: %s", subject)
        return True
    except Exception as exc:
        logger.exception("Failed to send email (%s): %s", subject, exc)
        return False


def _send_to_customer(subject, body, recipient):
    """Send an email to a customer (not the admin)."""
    if not recipient or not _is_configured():
        logger.info("Email not configured â€” skipping customer email: %s", subject)
        return False
    try:
        send_mail(
            subject=subject,
            message=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient],
            fail_silently=False,
        )
        logger.info("Sent customer email: %s â†’ %s", subject, recipient)
        return True
    except Exception as exc:
        logger.exception("Failed to send customer email (%s): %s", subject, exc)
        return False


def send_booking_notification(booking):
    """Email when a new booking request comes in."""
    subject = f"[TechErrorClear] New booking â€” {booking.name}"
    service = booking.service.title if booking.service else "(not chosen)"
    body = "\n".join([
        "New booking request on TechErrorClear",
        "",
        f"Name:    {booking.name}",
        f"Email:   {booking.email}",
        f"Phone:   {booking.phone or '(not given)'}",
        f"Service: {service}",
        f"Date:    {booking.preferred_date or '(flexible)'}",
        f"Time:    {booking.get_preferred_time_display() or '(any)'}",
        "",
        "Message:",
        booking.message or "(no message)",
        "",
        "â€”",
        f"Open in admin: https://techerrorclear.com/admin/business/booking/{booking.pk}/change/",
    ])
    return _send(subject, body)


def send_review_notification(review):
    """Email when a new review is submitted (still awaiting approval)."""
    subject = f"[TechErrorClear] New review â€” {review.name} ({review.rating}â˜…)"
    body = "\n".join([
        "New review submitted on TechErrorClear",
        "",
        f"Name:   {review.name}",
        f"Email:  {review.email or '(not given)'}",
        f"Rating: {review.rating} / 5",
        "",
        "Review:",
        review.text,
        "",
        "â€”",
        "Approve or reject in admin:",
        f"https://techerrorclear.com/admin/business/review/{review.pk}/change/",
    ])
    return _send(subject, body)


def send_status_change_notification(booking):
    """Email the customer when admin changes the booking status."""
    if not booking.email:
        return False

    status_info = {
        'confirmed': (
            "Booking confirmed",
            f"Hi {booking.name},\n\n"
            f"Great news â€” your booking with TechErrorClear is confirmed.\n\n"
            f"Service: {booking.service.title if booking.service else 'as discussed'}\n"
            f"Preferred date: {booking.preferred_date or 'flexible'}\n"
            f"Preferred time: {booking.get_preferred_time_display() or 'any'}\n\n"
            f"We will be in touch shortly to confirm the details.\n\n"
            f"â€” TechErrorClear"
        ),
        'completed': (
            "Your project is complete",
            f"Hi {booking.name},\n\n"
            f"Your project with TechErrorClear is now complete. Thank you for working with us!\n\n"
            f"If you have a moment, we would love to hear your feedback â€” leave a review at:\n"
            f"https://techerrorclear.com/reviews/\n\n"
            f"â€” TechErrorClear"
        ),
        'cancelled': (
            "Booking cancelled",
            f"Hi {booking.name},\n\n"
            f"Your booking with TechErrorClear has been cancelled.\n\n"
            f"If this was a mistake, or you would like to reschedule, reply to this email or book again at:\n"
            f"https://techerrorclear.com/booking/\n\n"
            f"â€” TechErrorClear"
        ),
    }

    if booking.status not in status_info:
        return False

    subject_tail, body = status_info[booking.status]
    return _send_to_customer(
        f"[TechErrorClear] {subject_tail}",
        body,
        booking.email,
    )


def send_review_approved_notification(review):
    """Email the reviewer when their review is approved."""
    if not review.email:
        return False
    subject = "[TechErrorClear] Your review is live"
    body = (
        f"Hi {review.name},\n\n"
        f"Thank you for your review â€” it's now live on our site.\n\n"
        f"See it at: https://techerrorclear.com/reviews/\n\n"
        f"â€” TechErrorClear"
    )
    return _send_to_customer(subject, body, review.email)

def send_booking_ack_to_customer(booking):
    """Auto-reply to the customer when they submit a booking."""
    if not booking.email:
        return False
    subject = "Thanks â€” we received your booking request"
    body = (
        f"Hi {booking.name},\n\n"
        f"Thanks for reaching out to TechErrorClear â€” we have received your booking "
        f"request and will reply within one business day.\n\n"
        f"Here is a summary of what you submitted:\n\n"
        f"Service:        {booking.service.title if booking.service else 'as discussed'}\n"
        f"Preferred date: {booking.preferred_date or 'flexible'}\n"
        f"Preferred time: {booking.get_preferred_time_display() or 'any'}\n"
        f"Message:        {booking.message or '(no message)'}\n\n"
        f"If anything looks wrong, just reply to this email.\n\n"
        f"â€” TechErrorClear\n"
        f"https://techerrorclear.com"
    )
    return _send_to_customer(subject, body, booking.email)


def send_review_ack_to_customer(review):
    """Auto-reply to the customer when they submit a review."""
    if not review.email:
        return False
    subject = "Thanks for your review"
    body = (
        f"Hi {review.name},\n\n"
        f"Thanks for leaving a review for TechErrorClear. Your review is in our "
        f"moderation queue and will appear on the site within a day or two "
        f"once we have read it.\n\n"
        f"â€” TechErrorClear\n"
        f"https://techerrorclear.com/reviews/"
    )
    return _send_to_customer(subject, body, review.email)


def send_contact_notification(obj):
    """Email admin when a contact message comes in."""
    subject = f"[TechErrorClear] New message - {obj.name}"
    body = "\n".join([
        "New contact message on TechErrorClear",
        "",
        f"Name:    {obj.name}",
        f"Email:   {obj.email}",
        f"Subject: {obj.subject or '(no subject)'}",
        "",
        "Message:",
        obj.message,
        "",
        "-",
        f"Open in admin: https://techerrorclear.com/admin/business/contactmessage/{obj.pk}/change/",
    ])
    return _send(subject, body)


def send_contact_ack_to_customer(obj):
    """Auto-reply to the customer when they submit a contact message."""
    if not obj.email:
        return False
    subject = "Thanks - we received your message"
    body = (
        f"Hi {obj.name},\n\n"
        f"Thanks for contacting TechErrorClear. We received your message and will "
        f"reply within one business day.\n\n"
        f"Your message:\n{obj.message}\n\n"
        f"- TechErrorClear\n"
        f"https://techerrorclear.com"
    )
    return _send_to_customer(subject, body, obj.email)
