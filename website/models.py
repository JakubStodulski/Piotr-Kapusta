from django.db import models
from django.db.models.manager import Manager
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from django.contrib.auth.models import User


class SiteSettings(models.Model):
    objects: Manager['SiteSettings']

    phone = models.CharField(_('Telefon'), max_length=50, default='790 655 900')
    email = models.EmailField(_('Email'), default='rpr.piotr.kapusta@gmail.com')
    address = models.TextField(_('Adres'), default='ul. 1 Maja 5/2a\n57-200 Ząbkowice Śląskie\nPolska')
    facebook_url = models.URLField(_('Facebook'), blank=True)
    linkedin_url = models.URLField(_('LinkedIn'), blank=True)
    twitter_url = models.URLField(_('Twitter/X'), blank=True)
    instagram_url = models.URLField(_('Instagram'), blank=True)
    hero_title = models.CharField(_('Tytuł Hero'), max_length=200, default='Piotr Kapusta')
    hero_subtitle = models.CharField(_('Podtytuł Hero'), max_length=300, default='Radca Prawny | Profesjonalna obsługa prawna')
    hero_description = models.TextField(_('Opis Hero'), default='Zapewniam kompleksową obsługę prawną dla osób fizycznych i przedsiębiorców. Doświadczenie, profesjonalizm i indywidualne podejście do każdej sprawy.')
    about_bio = models.TextField(_('Biografia'), default='Jestem licencjonowanym radcą prawnym z wieloletnim doświadczeniem w obsłudze prawnej osób fizycznych i przedsiębiorców. Ukończyłem studia prawnicze oraz aplikację radcowską, stale podnosząc swoje kwalifikacje zawodowe.')
    about_experience = models.TextField(_('Doświadczenie'), default='Ponad 10 lat praktyki prawniczej\nSpecjalizacja w prawie cywilnym i handlowym\nObsługa prawna firm i przedsiębiorców\nReprezentacja przed sądami i urzędami')
    about_achievements = models.TextField(_('Osiągnięcia'), default='Wygrane sprawy sądowe\nSatysfakcja klientów\nCertyfikaty i szkolenia zawodowe\nCzłonek Okręgowej Izby Radców Prawnych')
    meta_description = models.TextField(_('Meta opis SEO'), blank=True)
    meta_keywords = models.TextField(_('Meta słowa kluczowe SEO'), blank=True)

    class Meta:
        verbose_name = _('Ustawienia strony')
        verbose_name_plural = _('Ustawienia strony')

    def __str__(self) -> str:
        return str(_('Ustawienia strony'))

    @classmethod
    def get_settings(cls) -> 'SiteSettings':
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Service(models.Model):
    objects: Manager['Service']

    title = models.CharField(_('Tytuł'), max_length=200)
    description = models.TextField(_('Opis'))
    price = models.CharField(_('Cena'), max_length=100, blank=True)
    icon = models.CharField(_('Ikona Bootstrap'), max_length=100, default='bi-briefcase',
                            help_text=_('np. bi-briefcase, bi-scales, bi-building'))
    image = models.ImageField(_('Zdjęcie'), upload_to='services/', blank=True, null=True)
    order = models.PositiveIntegerField(_('Kolejność'), default=0)
    is_active = models.BooleanField(_('Aktywna'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Usługa')
        verbose_name_plural = _('Usługi')
        ordering = ['order', 'title']

    def __str__(self) -> str:
        return self.title


class GalleryCategory(models.Model):
    objects: Manager['GalleryCategory']

    name = models.CharField(_('Nazwa kategorii'), max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name = _('Kategoria galerii')
        verbose_name_plural = _('Kategorie galerii')

    def __str__(self) -> str:
        return self.name


class GalleryImage(models.Model):
    objects: Manager['GalleryImage']

    title = models.CharField(_('Tytuł'), max_length=200)
    image = models.ImageField(_('Zdjęcie'), upload_to='gallery/')
    category = models.ForeignKey(GalleryCategory, on_delete=models.SET_NULL, null=True, blank=True,
                                 verbose_name=_('Kategoria'), related_name='images')
    description = models.TextField(_('Opis'), blank=True)
    order = models.PositiveIntegerField(_('Kolejność'), default=0)
    is_active = models.BooleanField(_('Aktywna'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Zdjęcie w galerii')
        verbose_name_plural = _('Zdjęcia w galerii')
        ordering = ['order', '-created_at']

    def __str__(self) -> str:
        return self.title


class BlogCategory(models.Model):
    objects: Manager['BlogCategory']

    name = models.CharField(_('Nazwa'), max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name = _('Kategoria bloga')
        verbose_name_plural = _('Kategorie bloga')

    def __str__(self) -> str:
        return self.name


class BlogPost(models.Model):
    objects: Manager['BlogPost']

    title = models.CharField(_('Tytuł'), max_length=300)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(BlogCategory, on_delete=models.SET_NULL, null=True, blank=True,
                                 verbose_name=_('Kategoria'), related_name='posts')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name=_('Autor'))
    image = models.ImageField(_('Zdjęcie'), upload_to='blog/', blank=True, null=True)
    excerpt = models.TextField(_('Skrót'), max_length=500, blank=True)
    content = models.TextField(_('Treść'))
    is_published = models.BooleanField(_('Opublikowany'), default=True)
    published_at = models.DateTimeField(_('Data publikacji'), default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Wpis bloga')
        verbose_name_plural = _('Wpisy bloga')
        ordering = ['-published_at']

    def __str__(self) -> str:
        return self.title

    def get_absolute_url(self) -> str:
        from django.urls import reverse
        return reverse('blog_detail', kwargs={'slug': self.slug})


class Review(models.Model):
    objects: Manager['Review']

    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]
    author_name = models.CharField(_('Imię i nazwisko'), max_length=200)
    author_title = models.CharField(_('Stanowisko / firma'), max_length=200, blank=True)
    content = models.TextField(_('Treść opinii'))
    rating = models.IntegerField(_('Ocena'), choices=RATING_CHOICES, default=5)
    is_active = models.BooleanField(_('Aktywna'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Opinia')
        verbose_name_plural = _('Opinie')
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.author_name} - {self.rating}★'


class ContactMessage(models.Model):
    objects: Manager['ContactMessage']

    name = models.CharField(_('Imię i nazwisko'), max_length=200)
    email = models.EmailField(_('Email'))
    phone = models.CharField(_('Telefon'), max_length=50, blank=True)
    subject = models.CharField(_('Temat'), max_length=300)
    message = models.TextField(_('Wiadomość'))
    is_read = models.BooleanField(_('Przeczytana'), default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Wiadomość kontaktowa')
        verbose_name_plural = _('Wiadomości kontaktowe')
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.name} - {self.subject}'
