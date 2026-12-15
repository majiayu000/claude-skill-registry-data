---
name: test-data
description: Generate synthetic test data - bulk records, fixtures, seed files, edge-case inputs, or API payload variants. Use when the user needs fake data for a test, a fixture, a database seed, or a load run.
---

# Test data

## Before you start
- Work from a schema, a data contract, or a fake example. If the input looks like real personal or customer data, stop and ask the user to replace it.
- Use the format, locale, and language the user names. If the repository already has data factories or a generator, extend them instead of adding new tooling.

## Steps
1. For more than 20 rows, write a generator script with a fixed seed and run it. Do not type rows by hand. State the seed and the command to re-run it. If you cannot run code here, give the script and the command, and say the data is not generated or checked yet.
2. For edge cases, group inputs by category (boundaries, empty and null, length, encoding and special characters, formats, duplicates) and say what each one tests.
3. For API payloads, give one valid baseline, then one invalid variant per validation rule. Change one field at a time.

## Rules
- Use only values reserved for testing: reserved domains such as example.com, phone numbers from ranges set aside for fiction or testing in the target country, and the payment provider's published test cards. If you do not know a reserved range for a field, say so. Do not make one up.
- After generating, list which constraints you checked (uniqueness, references between records, check digits, date order, business rules) and which you could not check.