from django.urls import path
from . import views


urlpatterns = [
    path('first_message/', views. first_message_view, name='first_message'),
    path('secont_messege/', views. secontd_message_view, name='secont_message')   
]