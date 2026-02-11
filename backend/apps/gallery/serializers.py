from rest_framework import serializers
from .models import GalleryCategory, GalleryImage


class GalleryImageSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = GalleryImage
        fields = [
            'id', 'category', 'category_name', 'title', 'image',
            'description', 'is_featured', 'is_active', 'sort_order',
            'created_at',
        ]


class GalleryCategorySerializer(serializers.ModelSerializer):
    images = GalleryImageSerializer(many=True, read_only=True)
    image_count = serializers.IntegerField(source='images.count', read_only=True)

    class Meta:
        model = GalleryCategory
        fields = ['id', 'name', 'slug', 'sort_order', 'images', 'image_count']
