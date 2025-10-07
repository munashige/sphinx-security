# sphinx-security
An extension for the Sphinx documentation engine to protect  content with a password

## Usage

1. Paste the extension into the `_extension` folder (default for sphinx docs) or whenever else .
2. In the `conf.py` add:
- `admin_password = "123"  # Set your password here`
- ```
  extensions = [
    # ... other extensions ...
    'password_protection'
  ]
```

