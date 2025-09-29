from django.urls import path
from . import views


app_name = 'core'


urlpatterns = [
path('', views.dashboard, name='dashboard'),
path('project/<int:pk>/', views.project_detail, name='project_detail'),
path("login/", views.user_login, name="login"),
path("logout/", views.user_logout, name="logout"),
path("product/<str:code>/", views.product_detail, name="product_detail"),
# sản phẩm
path("products/", views.product_list, name="product_list"),
path("product/<str:code>/", views.product_detail, name="product_detail"),
]