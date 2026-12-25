# Employee Contract Manager - Odoo 20

Module: `bhs_employee_contract`
Version: `20.0.1.0.4`

## Changes

Map trainee to hr.employee.type; update rights/menus/filters; group expiry notices by contract and suppress repeats.

20.0.1.0.4: Days left is blank for contracts without end date (0 only on the last day). Expiry notices are titled "Employee X's contract" in Discuss and in the e-mail instead of the contract date. In Discuss the title applies to every message on an employee's contract (hr.version), not only to expiry notices: the stored messages carry no mark that tells a notice apart.

## Verification

20.0.1.0.4: sixty-four tests passed on CE/EE; list and Discuss checked in a browser.

Previous release: Browser role checks and 31 cron/role tests passed per CE/EE edition with paid Secure Access Manager installed. Complete Free suite: 203 tests per CE/EE edition; zero test failures or errors.

## Limits

Days left of a contract without end date is still 0 in exports and through the API.

SMTP mocked; one mock case logs missing sender despite zero test failures. Real v19 upgrade unverified.
