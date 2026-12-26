from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.member_registration, name="member_registration"),
    path("", views.member_list, name="member_list"),
    path("<int:pk>/", views.member_detail, name="member_detail"),
    path("<int:pk>/edit/", views.member_update, name="member_update"),
]