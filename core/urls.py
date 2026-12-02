from django.urls import path
from . import views

urlpatterns = [

    path ('', views.home, name='home'),
<<<<<<< Updated upstream
=======
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='accounts/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='login'),
        name='logout'
    ),
    path('activities/', views.activity_list, name='activity_list'),
    path('activities/add/', views.activity_add, name='activity_add'),
    path('activities/<int:pk>/edit/', views.activity_edit, name='activity_edit'),
    path('activities/<int:pk>/delete/', views.activity_delete, name='activity_delete'),
>>>>>>> Stashed changes

]