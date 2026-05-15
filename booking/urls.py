from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('cricket/', views.cricket, name='cricket'),

    path('football/', views.football, name='football'),

    path('tennis/', views.tennis, name='tennis'),

    path('badminton/', views.badminton, name='badminton'),

    path('swimming/', views.swimming, name='swimming'),

    path('success/', views.success, name='success'),

    # Authentication URLs

    path('register/', views.register_view, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

]