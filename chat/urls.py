from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup/', views.signup, name='signup'),
    path('create-room/', views.create_room, name='create_room'),
    path('room/<str:room_name>/', views.room, name='room'),
]
