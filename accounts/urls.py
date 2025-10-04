from django.urls import path
from .import views
urlpatterns=[
   path('home/login_student/profile/<str:roll_number>/',views.profile,name='pro'),
    path('home/login_teacher/table/',views.detail),
    path('home/login_teacher/table/new_user/',views.new_user),
    path('home/login_teacher/logout/',views.logout_views),
   path('home/login_student/profile/<str:roll_number>/passwordchange/',views.passwordchange),
    path('home/login_teacher/password_change/',views.password_change),
    path('home/login_teacher/table/remove/<str:roll_number>/',views.rem),

]