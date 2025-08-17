from pets_app.models import Pet
from django.db.models import Q
from core_app.models import SliderImage 
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect, get_object_or_404
from core_app.forms import SlideForm
from django.utils.translation import gettext as _
from django.views.i18n import set_language as django_set_language

def about_page(request):
    message = _("Welcome to PetBridge")
    return render(request, 'core_app/about.html', {'message': message})

def set_language(request):
    return django_set_language(request)

def home_view(request):
    species = request.GET.get('species', '').strip()
    location = request.GET.get('location', '').strip()
    slides = SliderImage.objects.filter(is_active=True).order_by('-created_at')[:10]
    pets = Pet.objects.filter(is_active=True).prefetch_related('photos')

    if request.user.is_authenticated:
        pets = pets.exclude(user=request.user)

    if species:
        pets = pets.filter(translations__species__icontains=species)
    if location:
        pets = pets.filter(location__icontains=location)

    return render(request, 'core_app/home.html', {
        'pets': pets,
        'slides': slides,
        'species_query': species,
        'location_query': location
    })


# ✅ Show all slides
@staff_member_required
def manage_slides(request):
    slides = SliderImage.objects.all().order_by('-created_at')[:10]  # Limit to latest 10
    return render(request, 'slides_app/manage_slides.html', {'slides': slides})

# ✅ Create new slide
@staff_member_required
def add_slide(request):
    if request.method == 'POST':
        form = SlideForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('slide_manage')
    else:
        form = SlideForm()
    return render(request, 'slides_app/add_slide.html', {'form': form})

# ✅ Delete slide
@staff_member_required
def delete_slide(request, slide_id):
    slide = get_object_or_404(SliderImage, id=slide_id)
    slide.delete()
    return redirect('slide_manage')

