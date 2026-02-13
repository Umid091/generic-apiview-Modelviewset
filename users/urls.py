from django.urls import path

from .views import *


urlpatterns=[
    path('list/',UserstList.as_view()),
    path('create/',UsersCreate.as_view()),
    path('detail/<int:pk>',UsersDetail.as_view()),
    path('delete/<int:pk>', UsersDelete.as_view()),
    path('update/<int:pk>',UsersUpdate.as_view()),

]

