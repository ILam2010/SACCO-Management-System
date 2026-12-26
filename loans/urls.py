
from django.urls import path
from . import views

urlpatterns = [
    path("apply/", views.loan_application_create, name="loan_application_form"),

    path("", views.loan_application_list, name="loan_application_list"),

    path("<int:pk>/", views.loan_application_detail, name="loan_application_detail"),

    path("<int:pk>/review/", views.loan_officer_review, name="loan_officer_review"),
]
