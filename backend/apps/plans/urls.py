from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('plans', views.MembershipPlanViewSet)
router.register('memberships', views.MemberMembershipViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
