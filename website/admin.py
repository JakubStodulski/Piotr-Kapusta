from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import (SiteSettings, Service, GalleryCategory, GalleryImage,
                     BlogCategory, BlogPost, Review, ContactMessage)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        (_('Dane kontaktowe'), {
            'fields': ('phone', 'email', 'address')
        }),
        (_('Media społecznościowe'), {
            'fields': ('facebook_url', 'linkedin_url', 'twitter_url', 'instagram_url'),
            'classes': ('collapse',)
        }),
        (_('Sekcja Hero'), {
            'fields': ('hero_title', 'hero_subtitle', 'hero_description')
        }),
        (_('O mnie'), {
            'fields': ('about_bio', 'about_experience', 'about_achievements')
        }),
        (_('SEO'), {
            'fields': ('meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'order', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    ordering = ('order',)


@admin.register(GalleryCategory)
class GalleryCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'order', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'category')
    search_fields = ('title', 'description')


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'is_published', 'published_at')
    list_editable = ('is_published',)
    list_filter = ('is_published', 'category', 'author')
    search_fields = ('title', 'content', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    raw_id_fields = ('author',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'author_title', 'rating', 'is_active', 'created_at')
    list_editable = ('is_active',)
    list_filter = ('is_active', 'rating')
    search_fields = ('author_name', 'content')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    list_editable = ('is_read',)
    list_filter = ('is_read',)
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'phone', 'subject', 'message', 'created_at')

    def has_add_permission(self, request):
        return False


admin.site.site_header = _('Kancelaria Radcy Prawnego - Panel Administracyjny')
admin.site.site_title = _('Panel Administracyjny')
admin.site.index_title = _('Zarządzanie stroną')
