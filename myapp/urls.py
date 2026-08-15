from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.signUp, name = 'signUp'),
    path('signin/',views.signIn, name = 'signIn'),
    path('profile/',views.profile, name='profile'),
    path('logout/',views.logOut, name='logOut'),
    path('change_pass/',views.pass_change, name='pass_change'),
    path('reset_pass/', views.reset_change, name='resetpassword'),
    path('edit_user/', views.edit_user, name='edit_user'),
       
]
