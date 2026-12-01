# contacts

Helpers for the contacts importer.

## Phone numbers

`normalize_phone` turns North American numbers into E.164 form: `+1` followed by ten digits.

- Spaces, dots, dashes and brackets are ignored. Any other character, letters included,
  is an error.
- A leading `+1` or `1` is the country code and is dropped before counting digits.
- Exactly ten digits must remain.
- The area code (the first three of those ten digits) never starts with 0 or 1.

Input that breaks any of these rules raises `ValueError`.
