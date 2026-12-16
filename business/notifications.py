"""Email notifications for ProjectNest.

Called from business/views.py after a successful form save.
Failures are logged but never break the form submission.
"""
import logging

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def _recipient():
    return (
        getattr(settings, 'ADMIN_EMAIL', '')
        or getattr(settings, 'EMAIL_HOST_USER', '')
        or ''
    )


def _send(subject, body):
    to = _recipient()
    if not to or not getattr(settings, 'EMAIL_HOST_USER', ''):
        logger.info(
            "Email not configured — skipping notification: %s", subject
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


def send_booking_notification(booking):
    """Email when a new booking request comes in."""
    subject = f"[ProjectNest] New booking — {booking.name}"
    service = booking.service.title if booking.service else "(not chosen)"
    body = "\n".join([
        "New booking request on ProjectNest",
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
        "—",
        f"Open in admin: http://127.0.0.1:8000/admin/business/booking/{booking.pk}/change/",
    ])
    return _send(subject, body)


def send_review_notification(review):
    """Email when a new review is submitted (still awaiting approval)."""
    subject = f"[ProjectNest] New review — {review.name} ({review.rating}★)"
    body = "\n".join([
        "New review submitted on ProjectNest",
        "",
        f"Name:   {review.name}",
        f"Email:  {review.email or '(not given)'}",
        f"Rating: {review.rating} / 5",
        "",
        "Review:",
        review.text,
        "",
        "—",
        "Approve or reject in admin:",
        f"http://127.0.0.1:8000/admin/business/review/{review.pk}/change/",
    ])
    return _send(subject, body)