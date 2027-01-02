---
name: synthetic-pii-generator
description: "Use when seeding non-production environments, building demo data, or replacing real personal data in copied datasets. Generates fake but valid-looking PII: names, emails, phones, addresses, national IDs and SSNs, Luhn-valid test card numbers and birth dates, never real people's data."
---

# synthetic-pii-generator

## Overview

**Synthetic PII** is data that **looks like** the real thing (passes
the same format validators) but **never matches** a real person. This
skill wraps the synthetic-data libraries
(`faker-data`,
the `synthetic-data-toolkit` generators) with PII-specific
constraints to produce format-valid but identity-safe values.

**Default: Faker (Python)** - broadest locale coverage and the most
PII-aware defaults (RFC 2606 emails out of the box, deterministic
seeding via `Faker.seed()`). Use mimesis when the project needs
provider-level locale control (e.g. Japanese addresses with
prefecture accuracy); use Bogus for .NET projects that already
ship it.

## When to use

- Seeding a test environment that needs realistic-looking user
  records.
- Building demo / preview environments for sales, support, or
  customer onboarding.
- Replacing real PII in a database dump being moved to lower
  environments.
- Generating fixture rows for the
  `seed-data-curator` workflow.

## Step 1 - Identify the PII fields

For each field in the target schema, classify:

| Field                 | PII tier                                      |
|-----------------------|------------------------------------------------|
| Email                 | Direct (regulator-recognized PII).             |
| Full name             | Direct.                                        |
| Phone number          | Direct.                                        |
| Street address        | Direct.                                        |
| Date of birth (alone) | Indirect (combine with name → direct).         |
| Postal code (alone)   | Indirect.                                      |
| Government ID (SSN, ITIN, NIN, TIN, etc.) | Sensitive PII.            |
| Payment card number   | Sensitive PII (PCI scope; not GDPR PII per se). |
| Health record fields  | Special-category (GDPR Art. 9).                |
| User-generated content | Could embed PII; case-by-case.                |

This skill generates synthetic values for each - the matching
real-data pattern (format) without matching a real person.

## Step 2 - Use safe-by-construction values

### Email - RFC 2606 reserved domains

Per RFC 2606, these domains are **reserved for examples** and
guaranteed never to deliver to real mailboxes:

- `example.com`
- `example.org`
- `example.net`
- `*.example` (any subdomain)
- `*.test` / `*.invalid` / `*.localhost` (TLDs reserved for testing)

Only Python Faker defaults to them: `email()` has `safe=True` and draws
from `example.org` / `example.com` / `example.net`
([faker-internet](https://github.com/joke2k/faker/blob/master/faker/providers/internet/__init__.py)).
mimesis `Person.email()` defaults to real free-mail domains such as
`gmail.com` unless you pass `domains=['example.com']`
([mimesis-domains](https://github.com/lk-geimfari/mimesis/blob/master/mimesis/datasets/int/internet.py)),
and Bogus `Internet.Email()` uses free-mail providers while
`Internet.ExampleEmail()` uses `example.com`
([bogus-internet](https://github.com/bchavez/Bogus/blob/master/Source/Bogus/DataSets/Internet.cs)).
**Never override to a real domain in synthetic-PII mode** - even if your
test fixture has good intentions, an integration that actually
sends email will spam real recipients.

```python
from faker import Faker
fake = Faker()
fake.email()                       # 'roccelline1878@example.com' - safe
fake.email(domain='gmail.com')     # NEVER - could spam real users
```

### Phone numbers, government IDs, and card numbers

These need reserved test ranges, not generator defaults - a
format-valid random SSN, phone, or card can collide with a real one.
Emit the documented safe constants (US SSNs in an area SSA never
assigns, processor-published test card numbers, regional fictional
phone ranges) from the lookup tables:
[references/pii-lookup-tables.md](references/pii-lookup-tables.md).

**Never generate values from a real-issuance range.**

### Addresses - synthetic but plausibly local

```python
from mimesis import Address, Locale
addr = Address(Locale.JA)
addr.full_address()    # Japanese-format synthetic address
```

Mimesis / Faker generate format-valid addresses but not real
addresses. For absolute safety, prefix the address with `[TEST]`
or use the example-street convention (`100 Test St`).

### Date of birth - restrict the range

```python
from faker import Faker
fake = Faker()
fake.date_of_birth(minimum_age=18, maximum_age=80)
```

Restrict DOB to plausible ranges; combined with synthetic name +
address, the result is structurally complete without identifying
a real person.

## Step 3 - Persist synthetic markers

Mark every generated PII field as synthetic so a downstream review
can confirm the dataset's safety:

```yaml
# fixtures/users-test.yaml
users:
  - id: u1
    email: alice.doe-synthetic@example.com    # Suffix 'synthetic' for clarity
    name: Alice Doe
    phone: '+1 202-555-0123'                  # 555-01XX fictional block
    ssn: '666-12-3456'                        # Area 666: never assigned by SSA
    card: '4242 4242 4242 4242'               # Stripe Visa test card
    _synthetic: true                          # Marker for audit
```

The `_synthetic: true` marker is a contract - every consumer
respects it (e.g. a "clear synthetic data" maintenance script can
delete all rows where `_synthetic = true` without affecting any
real production data).

## Output format

````markdown
## Synthetic PII generated for `<dataset-name>`

**Source factory library:** Faker (Python) | mimesis | Bogus | etc.
**Rows generated:** N
**PII tier breakdown:**
  - Direct: 4 fields (email, name, phone, address)
  - Indirect: 2 fields (zip, dob)
  - Sensitive: 2 fields (ssn, card)

### Safety guarantees

- All emails use RFC 2606 reserved domains.
- All phones use region-specific test ranges.
- All SSNs use an area number SSA never assigns (`000` or `666`).
- All cards are processor-published test card numbers, used verbatim.
- All rows tagged `_synthetic: true`.

### Verification commands

```bash
# Confirm every email is on an RFC 2606 name (yq reads YAML; jq only reads JSON)
yq '.users[].email' fixtures/users-test.yaml | grep -Ev '@(example\.(com|org|net)|([a-z0-9-]+\.)*(example|test|invalid|localhost))$' && echo 'WARNING: non-test domain found'

# Confirm every SSN uses an area SSA never assigns
yq '.users[].ssn' fixtures/users-test.yaml | grep -Ev '^(000|666)-' && echo 'WARNING: SSN outside the never-assigned areas'
```
````

## Anti-patterns

| Anti-pattern                                                | Why it fails                                                       | Fix |
|-------------------------------------------------------------|---------------------------------------------------------------------|-----|
| Faker email with `domain='gmail.com'`                        | Generates `<random>@gmail.com` - could match a real Gmail user.    | Always RFC 2606 domains. |
| Real-format SSN without test-range constraint                | Random 9-digit numbers occasionally hit a real-issuance range.    | Always use an area SSA never assigns (`000`, `666`); not `9XX`, which the IRS issues as ITINs. |
| Real card number ranges                                      | Even "fake" 16-digit Luhn-valid numbers can match a real BIN.     | Use processor-published test card numbers verbatim; never generate Luhn-valid numbers. |
| Copying production database to staging "for realism"          | Compliance violation; PII bleeds; legal exposure.                  | Always synthetic; never copy production rows. |
| Skipping the `_synthetic: true` marker                        | Cleanup scripts can't distinguish synthetic from real data.        | Always tag synthetic rows. |
| Generating PII for ID fields the system stores indefinitely  | Synthetic value persists even after the fixture lifecycle.         | Use predictable identifiers (e.g. `test-user-001`) for IDs; reserve synthetic generation for human-facing fields. |

## Limitations

- **Real-format vs. real-validation drift.** A bank's KYC validator
  may reject the never-assigned `000` / `666` SSN areas. Test against your
  validators; if they reject test ranges, choose another safe
  pattern.
- **Locale / regulatory coverage.** Some jurisdictions don't have
  documented test-range conventions for IDs. Use clearly-fake
  patterns (e.g. all-zero) as a fallback.
- **Doesn't replace tokenization.** For environments that need
  real shape but not real values across services, tokenization
  (real values stored encrypted; tokens flow through downstream)
  is a separate strategy.

## References

- [references/pii-lookup-tables.md](references/pii-lookup-tables.md) - phone, government-ID, and card test-range lookup tables.
- RFC 2606 - reserved top-level DNS names (`example.com` etc.) - https://www.rfc-editor.org/rfc/rfc2606.html
- SSA SSN randomization (areas 000, 666 and 900-999 never assigned as SSNs) - https://www.ssa.gov/employer/randomization.html
- IRS Publication 4757 (ITINs begin with 9; 4th-5th digits 50-65, 70-88, 90-92, 94-99) - https://www.irs.gov/pub/irs-pdf/p4757.pdf
- Stripe testing - https://docs.stripe.com/testing - canonical test
  cards.
- Adyen test card numbers - https://docs.adyen.com/development-resources/testing/test-card-numbers - alternative test card set.
- Python Faker `email()` safe default - https://github.com/joke2k/faker/blob/master/faker/providers/internet/__init__.py
- mimesis default email domains - https://github.com/lk-geimfari/mimesis/blob/master/mimesis/datasets/int/internet.py
- Bogus `Internet.Email()` / `ExampleEmail()` - https://github.com/bchavez/Bogus/blob/master/Source/Bogus/DataSets/Internet.cs
- yq output (scalars unwrapped by default) - https://mikefarah.gitbook.io/yq/usage/output-format
- NIST SP 800-122 - Guide to Protecting the Confidentiality of PII.
- `faker-data`,
  `synthetic-data-toolkit` - value-engine skills.
- `seed-data-curator` - downstream
  skill that uses this for E2E seed PII fields.
