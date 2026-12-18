
import logging

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def send_portal_notification(subject, message, recipient):
    if not recipient:
        logger.warning("Notification skipped: recipient email is empty.")
        return False

    try:
        sent = send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient],
            fail_silently=False,
        )

        if sent:
            logger.info("Email notification sent to %s", recipient)
            print(f"\nEMAIL SENT SUCCESSFULLY TO: {recipient}\n")
            return True

        logger.error("Email backend did not send email to %s", recipient)
        return False

    except Exception:
        logger.exception("Email notification failed for %s", recipient)
        return False


def send_application_status_email(application, old_status, new_status, note=""):
    subject = f"Application update: {application.job.title}"

    message = (
        f"Hello {application.applicant.get_full_name() or application.applicant.email},\n\n"
        "There is an update to your application.\n\n"
        f"Job: {application.job.title}\n"
        f"Company: {application.job.company.name}\n"
        f"Previous status: {dict(application.STATUS_CHOICES).get(old_status, old_status)}\n"
        f"New status: {dict(application.STATUS_CHOICES).get(new_status, new_status)}\n"
    )

    if note:
        message += f"\nRecruiter update:\n{note}\n"

    message += "\nRegards,\nJobPortal Team"

    return send_portal_notification(
        subject, message, application.applicant.email
    )


def send_interview_email(interview, event):
    application = interview.application
    candidate = application.applicant

    event_titles = {
        "scheduled": "Interview scheduled",
        "updated": "Interview details updated",
        "completed": "Interview marked as completed",
        "cancelled": "Interview cancelled",
    }

    event_title = event_titles.get(event, "Interview update")
    subject = f"{event_title}: {application.job.title}"

    message = (
        f"Hello {candidate.get_full_name() or candidate.email},\n\n"
        f"{event_title}.\n\n"
        f"Job: {application.job.title}\n"
        f"Company: {application.job.company.name}\n"
        f"Date and time: {interview.scheduled_at.strftime('%d %b %Y, %I:%M %p')}\n"
        f"Duration: {interview.duration_minutes} minutes\n"
        f"Status: {interview.get_status_display()}\n"
    )

    if interview.location:
        message += f"Location: {interview.location}\n"

    if interview.meeting_link:
        message += f"Meeting link: {interview.meeting_link}\n"

    message += "\nRegards,\nJobPortal Team"

    return send_portal_notification(
        subject, message, candidate.email
    )
