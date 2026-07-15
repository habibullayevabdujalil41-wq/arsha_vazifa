from django.urls import path
from . import views
from django.urls import include


urlpatterns = [
    path('', views.index, name='home'),
    path('portfolio_details/', views.portfolio_details, name='portfolio_details'),
    
]