from rest_framework import viewsets, permissions
from .models import GalleryCategory, GalleryImage
from .serializers import GalleryCategorySerializer, GalleryImageSerializer


class GalleryCategoryViewSet(viewsets.ModelViewSet):
    """ViewSet for gallery categories."""
    queryset = GalleryCategory.objects.prefetch_related('images').all()
    serializer_class = GalleryCategorySerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


class GalleryImageViewSet(viewsets.ModelViewSet):
    """ViewSet for gallery images."""
    queryset = GalleryImage.objects.filter(is_active=True).select_related('category')
    serializer_class = GalleryImageSerializer
    filterset_fields = ['category', 'is_featured']

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
