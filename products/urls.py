from django.urls import path
from .views import *

urlpatterns=[
    path('create-list/',CreateList.as_view()),
    path('delete-update-detail/<int:pk>',DetailUpdateDelete.as_view())
]