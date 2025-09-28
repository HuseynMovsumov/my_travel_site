from django import forms
from .models import Booking, ExcursionBooking

class TourBookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['date', 'participants', 'name', 'phone', 'email', 'comments']
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
                'required': True
            }),
            'participants': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'required': True
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'required': True
            }),
            'comments': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Дополнительные пожелания или вопросы'
            }),
        }
        labels = {
            'date': 'Дата тура',
            'participants': 'Количество участников',
            'name': 'Ваше имя',
            'phone': 'Телефон для связи',
            'email': 'Email',
            'comments': 'Комментарии',
        }

    def clean_participants(self):
        participants = self.cleaned_data.get('participants')
        if participants < 1:
            raise forms.ValidationError("Количество участников должно быть не менее 1")
        return participants

class ExcursionBookingForm(forms.ModelForm):
    class Meta:
        model = ExcursionBooking
        fields = ['date', 'participants', 'name', 'phone', 'email', 'comments']
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control',
                'required': True
            }),
            'participants': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'required': True
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'required': True
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'required': True
            }),
            'comments': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Дополнительные пожелания или вопросы'
            }),
        }
        labels = {
            'date': 'Дата экскурсии',
            'participants': 'Количество участников',
            'name': 'Ваше имя',
            'phone': 'Телефон для связи',
            'email': 'Email',
            'comments': 'Комментарии',
        }

    def clean_participants(self):
        participants = self.cleaned_data.get('participants')
        if participants < 1:
            raise forms.ValidationError("Количество участников должно быть не менее 1")
        return participants