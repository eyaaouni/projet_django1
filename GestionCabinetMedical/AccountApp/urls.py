from . import views
from django.urls import path

urlpatterns = [
    path('home/', views.home, name='appaccount_home'),
    path('doctors/', views.doctor_list, name='appaccount_doctors'),
]
