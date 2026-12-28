# Bug List

## Resolved

- **Fixed:** Django apps were not registered in project settings.
- **Fixed:** No root URL was configured.
- **Fixed:** The dependency manifest used UTF-16 encoding and unavailable
  framework/version pins.
- **Fixed:** Database primary-key settings produced system-check warnings.
- **Fixed:** The initial database models had no migrations or admin integration.
- **Fixed:** PostgreSQL environment configuration was added for `DATABASE_URL`
  and individual `DB_*` variables, with SQLite retained as the fallback.
- **Fixed:** PostgreSQL database creation and migration steps are documented.

## Remaining module-owner items

- Add module-specific user-facing views and forms for member, savings, shares,
  loan, repayment, and report workflows.
- Define production authentication and authorization policy per module owner.
- Add PostgreSQL deployment configuration if the demo requires it.
