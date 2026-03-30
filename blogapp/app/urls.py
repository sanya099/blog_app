from django.urls import path,include
from . import views
from .views import(
    UserPostListView,
    PostListView
)
urlpatterns = [
   path('', views.PostListView.as_view(), name='blog-home'),
    path('about/', views.about, name='blog-about'),
   path('user/<str:username>/',UserPostListView.as_view(),name='user-posts'), 
]