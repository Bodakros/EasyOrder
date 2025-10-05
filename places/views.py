from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Place


class PlaceListView(ListView):
    model = Place
    template_name = 'places/place_list.html'
    context_object_name = 'places'
    ordering = ['name']


class PlaceDetailView(DetailView):
    model = Place
    template_name = 'places/place_detail.html'
    context_object_name = 'place'

