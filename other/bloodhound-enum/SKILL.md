---
name: bloodhound-enum
description: "BloodHound/SharpHound collection and AD attack-path reading"
metadata:
  tags: "bloodhound,AD,domain-pentesting,Active Directory,LDAP,Kerberos,enumeration,ACL,trusts,attack-path,domain-controller"
  category: "tool"
---

# BloodHound.py AD Enumeration Methodology

BloodHound.py is the Python-based collector for BloodHound. Key advantages: **no execution on target** (remote collection via LDAP/DNS) + **comprehensive coverage** (users/groups/computers/sessions/ACLs/trusts) + **JSON output** (import into BloodHound GUI for attack-path analysis).

Project: https://github.com/dirkjanm/BloodHound.py

## Phase 1: Basic Collection

```bash
# Full collection (most common)
bloodhound-python -d corp.local -u user -p 'P@ssw0rd' -c All

# Specify domain controller IP
bloodhound-python -d corp.local -u user -p 'P@ssw0rd' -c All -dc 10.0.0.1

# Specify DNS server
bloodhound-python -d corp.local -u user -p 'P@ssw0rd' -c All -ns 10.0.0.1

# Output as compressed archive
bloodhound-python -d corp.local -u user -p 'P@ssw0rd' -c All --zip
```

## Phase 2: Authentication Methods

```bash
# Password auth
bloodhound-python -d corp.local -u user -p 'P@ssw0rd' -c All

# NTLM hash auth (Pass the Hash)
bloodhound-python -d corp.local -u user --hashes aad3b435b51404eeaad3b435b51404ee:hash -c All

# Kerberos auth
bloodhound-python -d corp.local -u user -p 'P@ssw0rd' -c All -k

# Using ccache ticket
export KRB5CCNAME=/tmp/krb5cc_user
bloodhound-python -d corp.local -u user -c All -k --auth-method kerberos
```

## Phase 3: Collection Method Selection

```bash
# Default collection (Group + LocalAdmin + Session + Trusts)
bloodhound-python -d corp.local -u user -p pass -c Default

# Group membership only
bloodhound-python -d corp.local -u user -p pass -c Group

# Local admins only
bloodhound-python -d corp.local -u user -p pass -c LocalAdmin

# Sessions only
bloodhound-python -d corp.local -u user -p pass -c Session

# ACL collection (analyze permission relationships)
bloodhound-python -d corp.local -u user -p pass -c ACL

# Trust relationships
bloodhound-python -d corp.local -u user -p pass -c Trusts
```

## Phase 4: Import and Analysis

After collection, import the JSON/ZIP files into BloodHound GUI:

```bash
# Start Neo4j (BloodHound backend)
sudo neo4j start

# Open BloodHound GUI, drag-and-drop JSON/ZIP files to import
# Common queries:
# - Find all Domain Admins
# - Shortest Path to Domain Admins
# - Find Kerberoastable Users
# - Find AS-REP Roastable Users
```

## Common Pentest Scenarios

| Scenario | Command |
|----------|---------|
| Full collection | `bloodhound-python -d corp.local -u user -p pass -c All --zip` |
| PTH collection | `bloodhound-python -d corp.local -u user --hashes LM:NT -c All` |
| ACL analysis only | `bloodhound-python -d corp.local -u user -p pass -c ACL` |
| Specify DC | `bloodhound-python -d corp.local -u user -p pass -c All -dc 10.0.0.1 -ns 10.0.0.1` |
