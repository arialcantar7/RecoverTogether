from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    path ('', views.home, name='home'),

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
    path('activities/<int:pk>/toggle/', views.activity_toggle,name='activity_toggle'),
    # Community
    path('posts/create/', views.create_post, name='create_post'),
    path('posts/<int:pk>/like/', views.like_post, name='like_post'),
    path('posts/<int:pk>/comment/', views.add_comment, name='add_comment'),

    # Recovery Journal
    path('journal/', views.journal, name='journal'),
    path('journal/<int:pk>/delete/',views.delete_journal_entry,name='delete_journal_entry'),

    path('emergency-contact/', views.emergency_contact, name='emergency_contact'),
    path('emergency-contact/delete/', views.emergency_contact_delete, name='emergency_contact_delete'),
]