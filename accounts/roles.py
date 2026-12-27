"""Role names and access helpers for the SACCO system."""

from functools import wraps

from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied
from django.contrib.auth.views import redirect_to_login


ADMINISTRATOR = "Administrator"
ACCOUNTANT = "Accountant"
LOAN_OFFICER = "Loan Officer"
LOAN_COMMITTEE_MEMBER = "Loan Committee Member"
SACCO_MEMBER = "SACCO Member"

ROLE_NAMES = (
    ADMINISTRATOR,
    ACCOUNTANT,
    LOAN_OFFICER,
    LOAN_COMMITTEE_MEMBER,
    SACCO_MEMBER,
)


def ensure_role_groups():
    """Create the supported role groups without replacing existing assignments."""
    for role_name in ROLE_NAMES:
        Group.objects.get_or_create(name=role_name)


def user_has_role(user, *role_names):
    return user.is_authenticated and (
        user.is_superuser or user.groups.filter(name__in=role_names).exists()
    )


def role_required(*role_names, login_url="accounts:login"):
    """Require an authenticated user assigned to at least one listed role."""

    def decorator(view_func):
        @wraps(view_func)
        def wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect_to_login(request.get_full_path(), login_url)
            if not user_has_role(request.user, *role_names):
                raise PermissionDenied
            return view_func(request, *args, **kwargs)

        return wrapped

    return decorator
