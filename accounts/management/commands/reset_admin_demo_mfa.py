from django.core.management.base import BaseCommand

from accounts.models import User


class Command(BaseCommand):
    help = (
        "One-time utility for the hosted public demo: clears admin_demo's TOTP "
        "enrollment so the next login shows a fresh QR code. Scoped to exactly "
        "that one hardcoded username -- not a general MFA-reset tool."
    )

    def handle(self, *args, **options):
        updated = User.objects.filter(username="admin_demo").update(totp_secret="", mfa_enabled=False)
        if updated:
            self.stdout.write(self.style.SUCCESS("admin_demo's MFA state was reset -- next login will show the enrollment QR."))
        else:
            self.stdout.write(self.style.WARNING("admin_demo not found -- nothing to reset."))
