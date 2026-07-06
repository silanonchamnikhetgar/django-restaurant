from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('product/', views.product, name='product'),
    path('contact/', views.contact, name='contact'),
]