from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('appareils/', views.appareil_list, name='appareil_list'),
    path('appareil/<int:pk>/', views.appareil_detail, name='appareil_detail'),
    path('appareil/new/', views.appareil_create, name='appareil_create'),
    path('appareil/<int:pk>/edit/', views.appareil_update, name='appareil_update'),
    path('appareil/<int:pk>/delete/', views.appareil_delete, name='appareil_delete'),

    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('profile/', views.profile, name='profile'),

    path('commander/<int:pk>/', views.commander_appareil, name='commander_appareil'),
    path('mes-commandes/', views.mes_commandes, name='mes_commandes'),
]