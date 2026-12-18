
from django.core.management.base import BaseCommand

from applications.models import (
    Application,
    ApplicationStatusHistory,
)


class Command(BaseCommand):
    help = (
        "Create a baseline status-history entry for applications "
        "that do not yet have status history."
    )

    def handle(self, *args, **options):
        applications = Application.objects.filter(
            status_history__isnull=True
        ).distinct()

        created_count = 0

        for application in applications.iterator():
            history = ApplicationStatusHistory.objects.create(
                application=application,
                from_status="",
                to_status=application.status,
                changed_by=None,
                note=(
                    "Existing application. This entry records the "
                    "status when history tracking was introduced. "
                    "Earlier status changes are unavailable."
                ),
            )

            # Preserve the original application date for this baseline.
            ApplicationStatusHistory.objects.filter(
                pk=history.pk
            ).update(changed_at=application.applied_at)

            created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Created {created_count} baseline history entries."
            )
        )
