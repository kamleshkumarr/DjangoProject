from .views import index, register_view, login_view, logout_view, home_view, tweet_list, tweet_create, tweet_delete, tweet_edit
from django.urls import path

urlpatterns = [
    path('', tweet_list , name='tweet_list'),
    path('create/', tweet_create , name='tweet_create'),
    path('<int:tweet_id>/delete/', tweet_delete , name='tweet_delete'),
    path('<int:tweet_id>/edit/', tweet_edit , name='tweet_edit'),
    
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
]