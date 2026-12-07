from __future__ import annotations

from factory import Sequence
from factory.django import DjangoModelFactory

from test_alliance_platform_frontend.models import User


class UserFactory(DjangoModelFactory):
    # A sequence rather than Faker so two users in a test never share an email; example.com is reserved by IANA,
    # so sending email to these addresses won't reach anyone
    email: Sequence[str] = Sequence(lambda n: f"user{n}@example.com")
    is_superuser = False

    class Meta:
        model = User
