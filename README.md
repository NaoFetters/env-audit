# env-audit

Compare a `.env` file against a `.env.example` template to catch configuration drift before it bites.

## Features

- Lists variables defined in the template but missing from your `.env`
- Lists extra variables present in `.env` but not in the template
- Flags keys whose value is empty
- Ignores comments, blank lines, `export ` prefixes and surrounding quotes
- Exits with a non-zero status when required keys are missing

## Requirements

Python 3.9+ (standard library only)

## Usage

```bash
python env_audit.py .env.example .env
```

Example output:

```
Missing (2): DATABASE_URL, SECRET_KEY
Extra (1): DEBUG
Empty (1): SMTP_PASSWORD
```

If `Missing` is non-empty the script exits with status code 1, which makes it
easy to plug into CI or a pre-commit hook. Both arguments are optional and
default to `.env.example` and `.env`.

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT
