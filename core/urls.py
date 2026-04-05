from django.urls import path
from . import views

urlpatterns = [
    path('',views.user_login,name="login"),
    path('home/', views.home, name='home'),
    path('delete/<int:id>/', views.delete_user, name='delete_user'),
    path('update/<int:id>',views.update_user,name="update_user"),
    path('logout/',views.user_logout,name="logout"),
    
]