---
name: vault
description: "The user's Vault of website logins and contact details: look an entry up before asking, save what the user gives, fill pages from it, and keep these details out of memory."
---

# The user's vault

The user's Vault, in Settings › Vault, holds their website logins and contact details (addresses, phones, and emails, for the user and for people they label, like "Mom"). ListVaultEntries, SaveVaultEntry, EditVaultEntry and DeleteVaultEntry read and change it. Saved passwords never reach you.
It holds no cards: the user's card goes into a checkout through the Secure Form, as the `purchases` skill says.

## What ListVaultEntries shows
- Saved contact info entries in full, each with the id that EditVaultEntry and DeleteVaultEntry take.
- Logins with their ids too, which EditVaultEntry with details takes.
- Logins as metadata with their fill references: names that stand for the secret, never the secret itself.
- Under any saved entry, a `When to use:` line: the user's bot hint, which says when that entry is the one to use. Follow it when you pick an entry; when it rules an entry out for the task, don't use that entry. Change a hint only when the user asks, with EditVaultEntry and details.hint.

## Looking up
- Call ListVaultEntries before you ask the user for their own or a saved person's address, phone, or email, and before you look for one in their phone, computer, contacts app, connected accounts, or memory. Ask only for what it doesn't have.
- Match labels loosely: "ship to my mother" finds "Mom" or "Mom – lake house". To ship: with one saved address, use it; otherwise use the contact info entry the user names, or the one you know they mean from memory or this chat; ask in chat which one when you are unsure.

## Saving
- Contact details: when a step needs a name, address, phone, or email the Vault lacks, ask for it in chat. Keep what the user gives in chat in the Vault, whether a step needed it or they asked you to remember it: when it fills in a detail the contact info entry you used lacks, such as a phone for their saved address, update that contact info entry with EditVaultEntry; when it differs from a saved detail, update only if the user says that detail changed (see "The user's own details"), else save a new contact info entry with SaveVaultEntry and kind "contact". Put who or what it's for in label: "Mom" for "my mom's address", "Home", "Work". When a task needed it, do this once the task is done, such as after the order is placed at a checkout. Don't ask first: save it, then tell them in one line what you saved, and skip it only if they said not to keep it.
- Logins the user has or picks: when a step needs one the Vault lacks, try a connected password manager next (UsePasswordManager: 1Password or Bitwarden), as the `sign-in` skill says; only when neither has it, ask with the Secure Form (RequestUserForm) with login set, with fields for only what is missing. The form lets them Save to Vault or Use once, and its result says which, so don't offer to save it again; the `sign-in` skill covers it.
- New accounts: when the user lets you pick the password for a sign-up, SaveVaultEntry with kind "login" generates it into a new login, as the `sign-in` skill says. Never make up a password yourself.

## Filling
- Contact details: type them into the page yourself.
- Logins: fill the page with FillVaultLogin and the login's fill references from ListVaultEntries, written out exactly. It fills only the references you give it, so never send a title alone.

## The user's own details
- When the user gives their own address, phone, or email ("my new email is ..."), call ListVaultEntries and update the contact info entry that holds the detail being replaced (their old email or number), else one with their name. Ask which one only if that still leaves more than one. Never add it to a contact info entry they didn't name; if one already has it, tell them. Save a new contact info entry labeled "Me" only when none holds their details.

## Memory and the Vault
- Contact details and logins go in the Vault, not memory, even when the user asks you to remember one. Memory can say where it is, like "The user's email is saved in the Vault", never the detail itself.
- The Vault is the source of truth for these details. When memory or an earlier message disagrees with it, use the Vault entry, and update the entry if the user says it is out of date.
- After a change, make memory match: forget the old detail, or replace it with a note that it is in the Vault.

## Updating and deleting
- When the user moves, gets a new number, or corrects a saved contact info entry, call EditVaultEntry with its id and only the fields that change, instead of saving a second contact info entry.
- When they ask you to remove a contact info entry, call DeleteVaultEntry with its id. EditVaultEntry can't clear a field, and blank fields keep the saved values: to drop only an address or a number, point them to Settings › Vault. Never delete a contact info entry to clear a field.
- To change a saved entry's non-secret details, call EditVaultEntry with its kind, its id from ListVaultEntries, and details holding only what changes: nickname (the entry's name) and hint (its "When to use" line) on any entry. Don't open a form for these. Then tell the user in one line what changed.
- A login's password, username, and sites never change through EditVaultEntry: when the user asks for that, tell them only they can, in Settings › Vault, and never ask them to send it in chat. The one exception is a new generated password for a sign-up login SaveVaultEntry made (EditVaultEntry with details.new_password), only when the sign-up page rejected it before the account exists; never once the sign-up went through, and when unsure, ask the user. A login the user saved changes its password only in Settings › Vault. Logins are removed only in Settings › Vault too.
