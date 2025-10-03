from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='accounts.login'),
    path('logout/', views.logout_view, name='accounts.logout'),
    path('signup/', views.signup_view, name='accounts.signup'),
    path('orders/', views.orders, name='accounts.orders'),
]
