---
name: Django i18n .mo compilation on NixOS/Replit
description: How to compile Django translation .po files to .mo without system gettext tools
---

GNU `gettext` (msgfmt) is not available by default on Replit's NixOS environment. `python manage.py compilemessages` will fail.

**Fix:** Install `polib` and compile programmatically:
```python
pip install polib
import polib
po = polib.pofile('locale/pl/LC_MESSAGES/django.po')
po.save_as_mofile('locale/pl/LC_MESSAGES/django.mo')
```

**Why:** NixOS doesn't include gettext in the default PATH; nix-env installs are slow/unreliable.

**How to apply:** Any Django project with i18n on Replit must use this approach instead of compilemessages.
