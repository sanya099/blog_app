from django.urls import path,include
from . import views
from .views import(
    UserPostListView,
    PostListView,
    PostDetailView,
    PostCreateView
)
urlpatterns = [
   path('', views.PostListView.as_view(), name='blog-home'),
    path('about/', views.about, name='blog-about'),
   path('user/<str:username>/',UserPostListView.as_view(),name='user-posts'), 
   path('post/<int:pk>/',PostDetailView.as_view(),name='post-detail'),
   path('post/new/',PostCreateView.as_view(),name='post-create'),
   
]