"""
API URL Configuration - All API endpoints.
"""
from django.urls import path, include

urlpatterns = [
    path('auth/', include('apps.accounts.urls')),
    path('members/', include('apps.members.urls')),
    path('trainers/', include('apps.trainers.urls')),
    path('plans/', include('apps.plans.urls')),
    path('bookings/', include('apps.bookings.urls')),
    path('attendance/', include('apps.attendance.urls')),
    path('payments/', include('apps.payments.urls')),
    path('enquiries/', include('apps.enquiries.urls')),
    path('gallery/', include('apps.gallery.urls')),
    path('notifications/', include('apps.notifications.urls')),
    path('analytics/', include('apps.analytics.urls')),
]
