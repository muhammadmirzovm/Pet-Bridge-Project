from django import forms
from .models import SliderImage

class SlideForm(forms.ModelForm):
    class Meta:
        model = SliderImage
        fields = ['title', 'image']
