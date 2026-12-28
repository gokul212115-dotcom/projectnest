from django import forms
from .models import Booking, ContactMessage, Review


class BookingForm(forms.ModelForm):
    # Honeypot — bots fill this, humans can't see it.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'hp',
            'tabindex': '-1',
            'autocomplete': 'off',
        }),
    )

    class Meta:
        model = Booking
        fields = ['name', 'email', 'phone', 'service',
                  'preferred_date', 'preferred_time', 'message']
        widgets = {
            'preferred_date': forms.DateInput(attrs={'type': 'date'}),
            'message': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'What are you building? Any tech preferences, deadline or deliverables?',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        qs = self.fields['service'].queryset
        self.fields['service'].queryset = qs.filter(is_active=True)
        self.fields['service'].empty_label = 'Choose a package...'


class ReviewForm(forms.ModelForm):
    # Honeypot — bots fill this, humans can't see it.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'hp',
            'tabindex': '-1',
            'autocomplete': 'off',
        }),
    )

    class Meta:
        model = Review
        fields = ['name', 'email', 'rating', 'text']
        widgets = {
            'rating': forms.RadioSelect,
            'text': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'What was the project like? What did you love about the delivery?',
            }),
        }


class ContactForm(forms.ModelForm):
    # Honeypot - bots fill this, humans can't see it.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'hp',
            'tabindex': '-1',
            'autocomplete': 'off',
        }),
    )

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'subject': forms.TextInput(attrs={'placeholder': 'e.g. Question about a mini project'}),
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'What would you like to ask?'}),
        }
