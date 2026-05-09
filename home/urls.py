from django.contrib import admin
from django.urls import path
from home import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('',views.home,name='home'),
    path('about',views.about,name='about'),
    path('services',views.services,name='services'),
    path('contact',views.contact,name='contact'),
    # urls.py
    path('search', views.search, name='search'),
    path('services/<str:category>', views.services_items, name='service_items'),
    path('product/<int:id>', views.product_detail),
    path('add-to-cart/<int:id>', views.add_to_cart),
    path('cart', views.cart),
    path('remove-from-cart/<int:id>', views.remove_from_cart),
    path('checkout', views.checkout),
    path('decrease/<int:id>', views.decrease),
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)