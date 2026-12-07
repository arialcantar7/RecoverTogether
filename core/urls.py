from django.urls import path
from . import views

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),

    # Recovery Calendar
    path('activities/', views.activity_list, name='activity_list'),
    path('activities/add/', views.activity_add, name='activity_add'),
    path('activities/<int:pk>/edit/', views.activity_edit, name='activity_edit'),
    path('activities/<int:pk>/delete/', views.activity_delete, name='activity_delete'),
    path('activities/<int:pk>/toggle/', views.activity_toggle, name='activity_toggle'),

    # Community
    path('posts/create/', views.create_post, name='create_post'),
    path('posts/<int:pk>/like/', views.like_post, name='like_post'),
    path('posts/<int:pk>/comment/', views.add_comment, name='add_comment'),

    # Recovery Journal
    path('journal/', views.journal, name='journal'),
    path('journal/<int:pk>/delete/', views.delete_journal_entry, name='delete_journal_entry'),

    # Emergency Contacts
    path('emergency-contact/', views.emergency_contact, name='emergency_contact'),
    path('emergency-contact/delete/', views.emergency_contact_delete, name='emergency_contact_delete'),

    # Explore Communities
    path('communities/', views.explore_communities, name='explore_communities'),
    path('communities/<str:category>/toggle/', views.toggle_community, name='toggle_community'),

    # Explore Communities
    path('communities/', views.explore_communities, name='explore_communities'),
    path('communities/<str:category>/toggle/', views.toggle_community, name='toggle_community'),

    # Post CRUD
    path('posts/<int:pk>/edit/',views.edit_post,name='edit_post'),

    path('posts/<int:pk>/delete/',views.delete_post,name='delete_post'),

    # Comment CRUD
    path('comments/<int:pk>/edit/',views.edit_comment,name='edit_comment'),

    path('comments/<int:pk>/delete/',views.delete_comment,name='delete_comment'),

    # Journal CRUD
    path('journal/<int:pk>/edit/',views.edit_journal_entry,name='edit_journal_entry'),
]