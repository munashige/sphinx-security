# sphinx-security
An extension for the Sphinx documentation engine to protect  content with a password

## Usage

1. Paste the extension into the `_extension` folder (default for sphinx docs) or whenever else (don't forget to update extensions path).
2. In the `conf.py` add:
- `admin_password = "123"  # Set your password here`
- ```
  extensions = [
    # ... other extensions ...
    'password_protection'
3. Make sure that sys and os are imported and sys path is enabled enabled in `conf.py`:

```
import os
import sys
sys.path.insert(0, os.path.abspath('_extensions'))
