# UK Government Engineering Standards — Python

Standards that apply when writing python code for UK Government digital services.

## Python

- Use logging module, not print() (PY-001)
- Type hints on public function signatures (PY-002)
- No raw SQL string construction (PY-003)
- No wildcard imports (PY-004)
- Django CSRF protection must not be disabled (PY-005)
- Flask secret key must not be hardcoded (PY-006)
- Use Django ORM or SQLAlchemy, not raw SQL (PY-007)
- Django DEBUG must be False in production config (PY-008)
- Pin dependencies with a lock file (PY-009)
- Use pathlib for file operations (PY-010)

## Source

From the [UK Government Engineering Standards](https://github.com/gds-dtx/engineering-standards) repository.
