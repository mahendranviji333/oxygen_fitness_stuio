from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.DashboardOverviewView.as_view(), name='dashboard'),
    path('traffic/', views.GymTrafficAnalysisView.as_view(), name='traffic-analysis'),
    path('peak-hours/', views.PeakHoursAnalyticsView.as_view(), name='peak-hours'),
    path('revenue/', views.RevenueReportsView.as_view(), name='revenue-reports'),
    path('slot-utilization/', views.SlotUtilizationView.as_view(), name='slot-utilization'),
    path('enquiry-conversion/', views.EnquiryConversionView.as_view(), name='enquiry-conversion'),
]
