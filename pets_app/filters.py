import django_filters
from .models import Pet

class PetFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label="Pet Name")
    location = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Pet
        fields = ['name', 'location', 'species', 'gender', 'purpose']
