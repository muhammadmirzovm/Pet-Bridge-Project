from django.contrib import admin
from .models import Pet, PetPhoto
from parler.admin import TranslatableAdmin

class PetPhotoInline(admin.TabularInline):
    model = PetPhoto
    extra = 1

class PetAdmin(TranslatableAdmin, admin.ModelAdmin):  # Shu yerda TranslatableAdmin ishlatiladi
    inlines = [PetPhotoInline]

admin.site.register(Pet, PetAdmin)
admin.site.register(PetPhoto)
