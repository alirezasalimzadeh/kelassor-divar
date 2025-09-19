from rest_framework.serializers import ModelSerializer

from ads.models import Category, Product


class AdsSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'