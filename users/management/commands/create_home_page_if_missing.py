import os

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from cms.api import create_page
from cms.models import Page, PageContent
from djangocms_versioning.helpers import get_version_for_content


class Command(BaseCommand):
    help = "Create and publish the home page if no home page exists yet."

    def add_arguments(self, parser):
        parser.add_argument("--title", default="Home")
        parser.add_argument("--slug", default="home")
        parser.add_argument("--template", default="cms-base.html")
        parser.add_argument("--language", default=None)

    def handle(self, *args, **options):
        User = get_user_model()

        if Page.objects.filter(is_home=True).exists():
            self.stdout.write(self.style.WARNING("A home page already exists, skipping."))
            return

        username = os.getenv("DJANGO_SUPERUSER_USERNAME", "admin")
        user = User.objects.filter(username=username).first() or User.objects.filter(
            is_superuser=True
        ).first()
        if user is None:
            raise CommandError(
                "No user available to attribute the page to. "
                "Run create_superuser_if_missing first."
            )

        language = options["language"] or settings.LANGUAGE_CODE

        with transaction.atomic():
            page = create_page(
                title=options["title"],
                template=options["template"],
                language=language,
                slug=options["slug"],
                created_by=user,
                in_navigation=True,
            )
            page.set_as_homepage(user)

            # The default PageContent manager only exposes *published* content
            # (versioning is enabled), so fetch the just-created draft via the
            # admin manager.
            content = PageContent.admin_manager.filter(page=page, language=language).first()
            version = get_version_for_content(content)
            version.publish(user)

        self.stdout.write(
            self.style.SUCCESS(f"Created and published home page '{options['title']}'.")
        )
