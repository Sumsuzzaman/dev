from django import forms

from .models import DailyNote


class DailyNoteForm(forms.ModelForm):
    class Meta:
        model = DailyNote
        fields = ['title']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter note title'}),
        }
        