from django.urls import path
from .import views
urlpatterns=[
    path('',views.login_student),
    path('register/',views.reg),
    path('profile/<str:roll_number>/logout/',views.logout_view),
 
]