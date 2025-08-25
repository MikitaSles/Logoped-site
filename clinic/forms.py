from django import forms
from .models import BookingRequest

class BookingForm(forms.ModelForm):
    class Meta:
        model = BookingRequest
        fields = ['name', 'phone', 'email', 'service', 'preferred_datetime', 'message']

class ContactForm(forms.Form):
    name = forms.CharField(
        label="Имя",
        max_length=200,
        widget=forms.TextInput(attrs={
            "placeholder": "Имя",
            "class": "w-full h-12 px-4 rounded-xl bg-white outline-none focus:ring-2 focus:ring-blue-300",
        })
    )
    phone = forms.CharField(
        label="Телефон",
        max_length=32,
        widget=forms.TextInput(attrs={
            "placeholder": "+375 -- --- -- --",
            "inputmode": "tel",
            "class": "w-full h-12 px-4 rounded-xl bg-white outline-none border border-black/40 focus:ring-2 focus:ring-blue-300",
        })
    )
    message = forms.CharField(
        label="Сообщение",
        required=False,
        widget=forms.Textarea(attrs={
            "placeholder": "Сообщение (необязательно)",
            "rows": 3,
            "class": "w-full px-4 py-3 rounded-xl bg-white outline-none focus:ring-2 focus:ring-blue-300",
        })
    )