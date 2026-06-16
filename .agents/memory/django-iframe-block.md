---
name: Django SecurityMiddleware blocks Replit canvas preview
description: Django's SecurityMiddleware sends headers that prevent the app from rendering in Replit's canvas/preview iframe
---

Django's `SecurityMiddleware` sends `Cross-Origin-Opener-Policy: same-origin` by default which prevents cross-origin iframes (like Replit's canvas preview) from loading the page.

**Fix:** Add to `settings.py`:
```python
SECURE_CROSS_ORIGIN_OPENER_POLICY = None
SECURE_REFERRER_POLICY = None
SECURE_CONTENT_TYPE_NOSNIFF = False
```

**Why:** Replit's canvas/webview preview embeds the app in a cross-origin iframe. The COOP header prevents this from working, resulting in a completely white page despite the server returning 200 OK.

**How to apply:** Every Django project on Replit should include these three settings in `settings.py` to ensure the canvas preview works correctly in development.
