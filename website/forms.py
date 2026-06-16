from django import forms
from django.utils.translation import gettext_lazy as _
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Imię i nazwisko'),
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': _('Adres email'),
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Numer telefonu (opcjonalnie)'),
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Temat wiadomości'),
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': _('Treść wiadomości'),
                'rows': 6,
            }),
        }
        labels = {
            'name': _('Imię i nazwisko'),
            'email': _('Email'),
            'phone': _('Telefon'),
            'subject': _('Temat'),
            'message': _('Wiadomość'),
        }
