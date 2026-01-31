from django.urls import path
from . import views

urlpatterns = [
  path('',views.HomeView.as_view(),name='home'),
  path('post/',views.PostListView.as_view(),name='post_list'),
  path('post/<int:pk>/',views.PostDetailView.as_view(),name='post_detail'),
  path('post/new/',views.PostCreateView.as_view(),name='post_create'),
  path('post/<int:pk>/edit/',views.PostUpdateView.as_view(),name='post_edit'),
  path('post/<int:pk>/delete/',views.PostDeleteView.as_view(),name='post_delete'),
  path('profile/<str:username>/',views.ProfileView.as_view(),name='profile'),
  path('profile/<int:pk>/edit/',views.ProfileUpdateView.as_view(),name='profile_edit'),
]
