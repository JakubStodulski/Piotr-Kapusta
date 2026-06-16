from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from website.models import (SiteSettings, Service, GalleryCategory, GalleryImage,
                             BlogCategory, BlogPost, Review)


class Command(BaseCommand):
    help = 'Creates default admin user and seed data'

    def handle(self, *args, **options):
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', '123')
            self.stdout.write(self.style.SUCCESS('Admin user created: admin / 123'))
        else:
            self.stdout.write('Admin user already exists.')

        # Site settings
        SiteSettings.get_settings()
        self.stdout.write('Site settings initialized.')

        # Seed services
        if not Service.objects.exists():
            services = [
                {'title': 'Prawo cywilne', 'description': 'Kompleksowa obsługa prawna w sprawach cywilnych, w tym reprezentacja przed sądami powszechnymi.', 'icon': 'bi-building', 'order': 1},
                {'title': 'Prawo gospodarcze', 'description': 'Obsługa przedsiębiorców, zakładanie spółek, umowy handlowe, negocjacje biznesowe.', 'icon': 'bi-briefcase', 'order': 2},
                {'title': 'Prawo pracy', 'description': 'Doradztwo w zakresie prawa pracy dla pracowników i pracodawców, spory sądowe.', 'icon': 'bi-people', 'order': 3},
                {'title': 'Prawo rodzinne', 'description': 'Rozwody, alimenty, podział majątku, sprawy opiekuńcze i adopcja.', 'icon': 'bi-house-heart', 'order': 4},
                {'title': 'Prawo nieruchomości', 'description': 'Umowy kupna-sprzedaży nieruchomości, zasiedzenia, prawo budowlane.', 'icon': 'bi-buildings', 'order': 5},
                {'title': 'Windykacja', 'description': 'Skuteczna windykacja należności, postępowania egzekucyjne, restrukturyzacja zadłużenia.', 'icon': 'bi-cash-stack', 'order': 6},
            ]
            for s in services:
                Service.objects.create(**s)
            self.stdout.write(self.style.SUCCESS('Services created.'))

        # Seed gallery categories and images
        if not GalleryCategory.objects.exists():
            cat_office, _ = GalleryCategory.objects.get_or_create(name='Kancelaria', slug='kancelaria')
            cat_team, _ = GalleryCategory.objects.get_or_create(name='Zespół', slug='zespol')
        else:
            cat_office = GalleryCategory.objects.filter(slug='kancelaria').first()
            cat_team = GalleryCategory.objects.filter(slug='zespol').first()

        if not GalleryImage.objects.exists():
            gallery_items = [
                {'title': 'Biuro kancelarii', 'image': 'gallery/office_lamp.jpg', 'category': cat_office, 'order': 1},
                {'title': 'Sala konferencyjna', 'image': 'gallery/gavel.jpg', 'category': cat_office, 'order': 2},
                {'title': 'Piotr Kapusta - portret', 'image': 'gallery/piotr_bw.jpg', 'category': cat_team, 'order': 3},
                {'title': 'Piotr Kapusta - ciemne tło', 'image': 'gallery/piotr_dark.jpg', 'category': cat_team, 'order': 4},
                {'title': 'Piotr Kapusta - szare tło', 'image': 'gallery/piotr_grey.jpg', 'category': cat_team, 'order': 5},
            ]
            for item in gallery_items:
                GalleryImage.objects.create(**item)
            self.stdout.write(self.style.SUCCESS('Gallery images created.'))

        # Seed blog categories
        if not BlogCategory.objects.exists():
            BlogCategory.objects.get_or_create(name='Prawo cywilne', slug='prawo-cywilne')
            BlogCategory.objects.get_or_create(name='Prawo gospodarcze', slug='prawo-gospodarcze')
            BlogCategory.objects.get_or_create(name='Aktualności', slug='aktualnosci')
            self.stdout.write('Blog categories created.')

        # Seed blog posts
        admin_user = User.objects.filter(username='admin').first()
        if not BlogPost.objects.exists() and admin_user:
            cat = BlogCategory.objects.first()
            BlogPost.objects.create(
                title='Jak wybrać dobrego radcę prawnego?',
                slug='jak-wybrac-dobrego-radce-prawnego',
                author=admin_user,
                category=cat,
                excerpt='Wybór odpowiedniego radcy prawnego to kluczowa decyzja. Podpowiadamy, na co zwrócić uwagę.',
                content='''Wybór radcy prawnego to jedna z najważniejszych decyzji, jakie możemy podjąć w obliczu problemów prawnych. 

Oto kilka kluczowych kwestii, na które warto zwrócić uwagę:

**Doświadczenie i specjalizacja**
Prawnik powinien specjalizować się w dziedzinie prawa, która dotyczy Twojej sprawy. Ogólna praktyka prawna często nie wystarcza przy skomplikowanych sprawach.

**Komunikacja**
Dobry radca prawny powinien być dostępny i komunikować się w sposób zrozumiały dla klienta, bez nadmiernego używania żargonu prawnego.

**Referencje i opinie**
Sprawdź opinie innych klientów oraz zapytaj o referencje. Doświadczenie innych może być cenną wskazówką.

**Transparentność kosztów**
Przed podjęciem współpracy upewnij się, że rozumiesz strukturę opłat i potencjalne koszty postępowania.''',
                is_published=True,
            )
            BlogPost.objects.create(
                title='Zmiany w prawie pracy 2024 – co warto wiedzieć?',
                slug='zmiany-w-prawie-pracy-2024',
                author=admin_user,
                category=cat,
                excerpt='Rok 2024 przyniósł istotne zmiany w polskim prawie pracy. Sprawdź, co się zmieniło.',
                content='''Rok 2024 przyniósł szereg istotnych zmian w polskim prawie pracy, które dotyczą zarówno pracowników, jak i pracodawców.

**Praca zdalna – nowe regulacje**
Przepisy dotyczące pracy zdalnej zostały sformalizowane i wprowadzone do Kodeksu pracy. Pracodawcy muszą teraz spełnić określone wymagania formalne.

**Urlop rodzicielski**
Zmiany w urlopach rodzicielskich wynikające z dyrektywy work-life balance.

**Kontrola trzeźwości**
Pracodawcy zyskali możliwość przeprowadzania prewencyjnych kontroli trzeźwości pracowników.

Skontaktuj się z naszą kancelarią, aby uzyskać szczegółowe informacje dostosowane do Twojej sytuacji.''',
                is_published=True,
            )
            self.stdout.write('Blog posts created.')

        # Seed reviews
        if not Review.objects.exists():
            reviews = [
                {'author_name': 'Anna Kowalska', 'author_title': 'Przedsiębiorca', 'content': 'Pan Piotr Kapusta to niezwykle kompetentny prawnik. Dzięki jego pomocy wygrałam trudną sprawę sądową. Polecam z całego serca!', 'rating': 5},
                {'author_name': 'Marek Nowak', 'author_title': 'Klient indywidualny', 'content': 'Profesjonalna obsługa, rzetelne doradztwo i zawsze na czas. Kancelaria godna zaufania.', 'rating': 5},
                {'author_name': 'Katarzyna Wiśniewska', 'author_title': 'Właściciel firmy', 'content': 'Współpraca z Kancelarią przy zakładaniu spółki przebiegła sprawnie i bezproblemowo. Dziękuję za zaangażowanie!', 'rating': 5},
                {'author_name': 'Tomasz Zieliński', 'author_title': 'Klient indywidualny', 'content': 'Pomoc w sprawie rodzinnej była wyjątkowo profesjonalna. Pan Mecenas wytłumaczył wszystko zrozumiale i udzielił świetnych porad.', 'rating': 4},
            ]
            for r in reviews:
                Review.objects.create(**r)
            self.stdout.write(self.style.SUCCESS('Reviews created.'))

        self.stdout.write(self.style.SUCCESS('All seed data initialized successfully!'))
