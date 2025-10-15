
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),                        
    path("meals/", views.meal_list, name="meal_list"),          
    path("meals/<int:pk>/", views.meal_detail, name="meal_detail"),
    path('shop/category/<int:category_id>/', views.meal_list_by_category, name='meal_list_by_category'),  
]
