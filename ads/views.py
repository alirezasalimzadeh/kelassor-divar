from django.shortcuts import render
from django.views import View
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from ads.serializer import AdsSerializer

from ads.models import Category, Product


class AddAdsView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = AdsSerializer


class CreateAdsView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = AdsSerializer


class UpdateAdsView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = AdsSerializer


class DeleteAdsView(DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = AdsSerializer


class DetailAdsView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = AdsSerializer
