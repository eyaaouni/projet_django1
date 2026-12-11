from . import views
from django.urls import path

urlpatterns = [
    path('home/<str:classe>/', views.home, name='appaccount_home'),
    path('doctors/', views.doctor_list, name='appaccount_doctors'),
    path('doctorsLV/', views.DoctorListView.as_view(), name='appaccount_doctors_list'),
    path('doctors/create/', views.createDoctorView.as_view(), name='appaccount_doctor_create'),
    path('doctors/<int:doctor_id>/', views.doctorDetail, name='appaccount_doctor_detail'),
    
]
