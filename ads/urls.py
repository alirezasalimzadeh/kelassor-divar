from django.urls import path

from ads.views import *

urlpatterns = [
    path('show/', AddAdsView.as_view()),
    path('create/', CreateAdsView.as_view()),
    path('update/<str:pk>', UpdateAdsView.as_view()),
    path('delete/<str:pk>', DeleteAdsView.as_view()),
    path('detail/<str:pk>', DetailAdsView.as_view()),
]