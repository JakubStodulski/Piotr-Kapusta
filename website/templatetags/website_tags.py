from django import template
from django.utils.safestring import mark_safe

register = template.Library()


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
