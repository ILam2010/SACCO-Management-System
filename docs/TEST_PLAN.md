# Test Plan

## Automated coverage

- Root route and service readiness response
- Member, account, savings, share, loan, and repayment record integration
- Loan repayment association
- Share total-value calculation
- Deposit and withdrawal account balance behavior

## Manual end-to-end smoke test

1. Start the server and open `/`.
2. Open `/admin/` and log in with a superuser.
3. Create a member.
4. Create a savings account for that member.
5. Record a deposit and confirm the account balance.
6. Record a share purchase.
7. Create an approved loan and a repayment.
8. Confirm all records appear with the module owners' domain rules.
