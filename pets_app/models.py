from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields

class Pet(TranslatableModel):
    GENDER_CHOICES = [('M', _('Male')), ('F', _('Female'))]
    PURPOSE_CHOICES = [
        ('Breeding', _('Breeding')),
        ('Selling', _('Selling')),
    ]

    # ➤ Bular tarjima qilinmaydigan, asosiy modelning o‘zida bo‘lishi kerak
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="pets")
    birthday = models.DateField()
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    location = models.CharField(max_length=100, default='Unknown')
    details_verified = models.BooleanField(default=False)

    # ➤ Faqat tarjima qilinadigan maydonlar
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
        biography = models.TextField(_('Biography'), blank=True),
        gender = models.CharField(_('Gender'), max_length=1, choices=GENDER_CHOICES),
        species = models.CharField(_('Species'), max_length=100),
        purpose = models.CharField(_('Purpose'), max_length=20, choices=PURPOSE_CHOICES),
    )

    def __str__(self):
        return self.safe_translation_getter('name', any_language=True) or f"Pet {self.id}"
    
class PetPhoto(models.Model):
    pet = models.ForeignKey(Pet, related_name='photos', on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='pet_photos/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pet.safe_translation_getter('name', any_language=True)} - {self.uploaded_at}"

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='liked_by')
    added_at = models.DateTimeField(auto_now_add=True)
