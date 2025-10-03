from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='movies.index'),
    path('<int:id>/', views.show, name='movies.show'),
    path('reviews/<int:review_id>/edit/', views.edit_review, name='reviews.edit'),
    path('reviews/<int:review_id>/delete/', views.delete_review, name='reviews.delete'),
]