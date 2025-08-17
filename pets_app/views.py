from django.shortcuts import render, redirect, get_object_or_404
from .models import Pet, PetPhoto, Favorite
from .forms import PetForm, PetPhotoForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.urls import reverse
from django.contrib import messages


@login_required
def pet_create(request):
    if request.method == 'POST':
        form = PetForm(request.POST, request.FILES)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.user = request.user
            pet.save()

            photos = request.FILES.getlist('photos')
            for photo in photos:
                PetPhoto.objects.create(pet=pet, photo=photo)

            messages.success(request, f'Pet "{pet.name}" created successfully!')
            return redirect('pet_detail', pk=pet.id)
    else:
        form = PetForm()
    return render(request, 'pets_app/pet_form.html', {'form': form})

@login_required
def pet_update(request, pk):
    pet = get_object_or_404(Pet, pk=pk, user=request.user)
    form = PetForm(request.POST or None, instance=pet)
    if form.is_valid():
        form.save()
        messages.success(request, f'Pet "{pet.name}" updated successfully.')
        return redirect('profile')
    return render(request, 'pets_app/pet_form.html', {'form': form})

@login_required
def pet_delete(request, pk):
    pet = get_object_or_404(Pet, pk=pk, user=request.user)
    if request.method == 'POST':
        pet.delete()
        messages.success(request, 'Pet deleted successfully.')
        return redirect('profile')
    return render(request, 'pets_app/pet_confirm_delete.html', {'pet': pet})

@login_required
def pet_detail(request, pk):
    pet = get_object_or_404(Pet, pk=pk)
    is_favorite = False
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, pet=pet).exists()

    context = {
        'pet': pet,
        'is_favorite': is_favorite,
    }
    return render(request, 'pets_app/pet_detail.html', context)

@login_required
def selling_list(request):
    species = request.GET.get('species')
    location = request.GET.get('location')
    
    selling_pets = Pet.objects.filter(translations__purpose='Selling', is_active=True)
    
    if species:
        selling_pets = selling_pets.filter(translations__species__icontains=species)
    if location:
        selling_pets = selling_pets.filter(location__icontains=location)

    context = {
        'selling_pets': selling_pets
    }
    return render(request, 'pets_app/selling_list.html', context)


@login_required
def breeding_list(request):
    species = request.GET.get('species')
    location = request.GET.get('location')

    breeding_pets = Pet.objects.filter(translations__purpose='Breeding', is_active=True).exclude(user=request.user)

    if species:
        breeding_pets = breeding_pets.filter(translations__species__icontains=species)
    if location:
        breeding_pets = breeding_pets.filter(location__icontains=location)

    context = {
        'breeding_pets': breeding_pets
    }
    return render(request, 'pets_app/breeding_list.html', context)

@login_required
def update_pet_photo(request, photo_id):
    photo = get_object_or_404(PetPhoto, id=photo_id, pet__user=request.user)

    if request.method == 'POST':
        form = PetPhotoForm(request.POST, request.FILES, instance=photo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Photo updated successfully.')
            return redirect('pet_detail', pk=photo.pet.id)
    else:
        form = PetPhotoForm(instance=photo)

    return render(request, 'pets_app/update_photo.html', {'form': form, 'photo': photo})

@login_required
def delete_pet_photo(request, photo_id):
    photo = get_object_or_404(PetPhoto, id=photo_id, pet__user=request.user)

    if request.method == 'POST':
        pet_id = photo.pet.id
        photo.delete()
        messages.success(request, 'Photo deleted successfully.')
        return redirect('pet_detail', pk=pet_id)

    return redirect('pet_detail', pk=photo.pet.id)

@login_required
def toggle_favorite(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    favorite, created = Favorite.objects.get_or_create(user=request.user, pet=pet)

    if not created:
        favorite.delete()
        messages.success(request, f'You removed "{pet.name}" from your favorites.')
    else:
        messages.success(request, f'You added "{pet.name}" to your favorites.')

    return redirect('pet_detail', pk=pet.id)

@login_required
def add_to_favorites(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    Favorite.objects.get_or_create(user=request.user, pet=pet)
    messages.success(request, f'You added "{pet.name}" to your favorites.')
    return redirect('pet_detail', pk=pet.id)

@login_required
def remove_from_favorites(request, pet_id):
    pet = get_object_or_404(Pet, id=pet_id)
    Favorite.objects.filter(user=request.user, pet=pet).delete()
    messages.success(request, f'You removed "{pet.name}" from your favorites.')
    return redirect('pet_detail', pk=pet.id)
