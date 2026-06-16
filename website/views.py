from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.utils.translation import gettext_lazy as _
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import (SiteSettings, Service, GalleryImage, GalleryCategory,
                     BlogCategory, BlogPost, Review, ContactMessage)
from .forms import ContactForm


def home(request):
    settings = SiteSettings.get_settings()
    services = Service.objects.filter(is_active=True)[:6]
    reviews = Review.objects.filter(is_active=True)[:6]
    gallery_images = GalleryImage.objects.filter(is_active=True)[:6]
    recent_posts = BlogPost.objects.filter(is_published=True)[:3]
    context = {
        'settings': settings,
        'services': services,
        'reviews': reviews,
        'gallery_images': gallery_images,
        'recent_posts': recent_posts,
    }
    return render(request, 'website/home.html', context)


def about(request):
    settings = SiteSettings.get_settings()
    context = {'settings': settings}
    return render(request, 'website/about.html', context)


def services(request):
    settings = SiteSettings.get_settings()
    all_services = Service.objects.filter(is_active=True)
    context = {'settings': settings, 'services': all_services}
    return render(request, 'website/services.html', context)


def gallery(request):
    settings = SiteSettings.get_settings()
    categories = GalleryCategory.objects.all()
    category_slug = request.GET.get('category', '')
    if category_slug:
        images = GalleryImage.objects.filter(is_active=True, category__slug=category_slug)
    else:
        images = GalleryImage.objects.filter(is_active=True)
    context = {
        'settings': settings,
        'images': images,
        'categories': categories,
        'active_category': category_slug,
    }
    return render(request, 'website/gallery.html', context)


def blog(request):
    settings = SiteSettings.get_settings()
    categories = BlogCategory.objects.all()
    category_slug = request.GET.get('category', '')
    if category_slug:
        posts = BlogPost.objects.filter(is_published=True, category__slug=category_slug)
    else:
        posts = BlogPost.objects.filter(is_published=True)
    context = {
        'settings': settings,
        'posts': posts,
        'categories': categories,
        'active_category': category_slug,
    }
    return render(request, 'website/blog.html', context)


def blog_detail(request, slug):
    settings = SiteSettings.get_settings()
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    related_posts = BlogPost.objects.filter(is_published=True).exclude(pk=post.pk)[:3]
    context = {
        'settings': settings,
        'post': post,
        'related_posts': related_posts,
    }
    return render(request, 'website/blog_detail.html', context)


def contact(request):
    settings = SiteSettings.get_settings()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, _('Dziękujemy! Twoja wiadomość została wysłana. Skontaktujemy się wkrótce.'))
            return redirect('contact')
        else:
            messages.error(request, _('Wystąpił błąd. Sprawdź formularz i spróbuj ponownie.'))
    else:
        form = ContactForm()
    context = {'settings': settings, 'form': form}
    return render(request, 'website/contact.html', context)


def robots_txt(request):
    domain = request.get_host()
    lines = [
        "User-agent: *",
        "Allow: /",
        f"Sitemap: https://{domain}/sitemap.xml",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


def favicon(request):
    from django.templatetags.static import static
    from django.http import HttpResponseRedirect
    return HttpResponseRedirect(static('website/images/favicon.ico'))
