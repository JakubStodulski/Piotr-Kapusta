import re
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def strip_lang_prefix(path):
    """Remove /xx/ language prefix from URL path so language switch stays on same page."""
    return re.sub(r'^/[a-z]{2}(-[a-z]+)?/', '/', str(path))


@register.filter
def stars(value):
    filled = int(value)
    empty = 5 - filled
    html = '<span class="text-warning">' + '★' * filled + '</span>'
    html += '<span class="text-muted">' + '★' * empty + '</span>'
    return mark_safe(html)


@register.filter
def split_lines(value):
    return [line.strip() for line in value.split('\n') if line.strip()]


@register.simple_tag
def active_link(request, url_name):
    from django.urls import reverse
    try:
        url = reverse(url_name)
        if request.path == url:
            return 'active'
    except Exception:
        pass
    return ''
