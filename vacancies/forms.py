from django import forms
from .models import Vacancy


class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy

        fields = [
            'title',
            'company',
            'city',
            'category',
            'salary',
            'description',
            'requirements',
            'contact_email'
        ]

        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'requirements': forms.Textarea(attrs={'rows': 4}),
        }