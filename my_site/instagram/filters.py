from django_filters.rest_framework import FilterSet
from .models import City, HashTag

class CityFilter(FilterSet):
    class Meta:
        model = City
        fields = {
            'city_name': ['exact']
        }

class HashTageFilter(FilterSet):
    class Meta:
        model = HashTag
        fields = {
            'hashtag_name': ['exact']
        }