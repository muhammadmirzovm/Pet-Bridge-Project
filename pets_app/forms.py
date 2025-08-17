from django import forms
from parler.forms import TranslatableModelForm
from .models import Pet, PetPhoto

class PetForm(TranslatableModelForm):
    class Meta:
        model = Pet
        fields = ['name', 'biography', 'birthday', 'gender', 'species', 'purpose', 'price', 'location', 'is_active']

class MultiFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True

class PetPhotoForm(forms.ModelForm):
    class Meta:
        model = PetPhoto
        fields = ['photo']
        widgets = {
            'photo': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*',
            }),
        }
        labels = {
            'photo': 'Upload New Photo'
        }
