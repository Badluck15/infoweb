from django.urls import path
from .import views
urlpatterns=[
    path('',views.teacherlogin),
    path('table/<int:id>',views.edit,name='edit'),
]