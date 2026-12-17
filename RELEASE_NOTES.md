# Employee Contract Manager - Odoo 20

Module: `bhs_employee_contract`
Version: `20.0.1.0.3`

## Changes

Map trainee to hr.employee.type; update rights/menus/filters; group expiry notices by contract and suppress repeats.

## Verification

Browser role checks and 31 cron/role tests passed per CE/EE edition with paid Secure Access Manager installed. Complete Free suite: 203 tests per CE/EE edition; zero test failures or errors.

## Limits

SMTP mocked; one mock case logs missing sender despite zero test failures. Real v19 upgrade unverified.
