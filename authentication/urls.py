from django.urls import path
from . import views

urlpatterns = [
    path('', views.register_page, name='register_page'),
    path('verify/', views.verify_page, name='verify_page'),
    path('resend/', views.resend_page, name='resend_page'),
]
