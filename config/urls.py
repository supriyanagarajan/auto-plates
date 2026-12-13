from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('index.html', views.home),
    path('about.html', views.about, name='about'),
    path('services.html', views.services, name='services'),
    path('products.html', views.products, name='products'),
    path('product-details.html', views.product_details, name='product_details'),
    path('schemes.html', views.schemes, name='schemes'),
    path('scheme-details.html', views.scheme_details, name='scheme_details'),
    path('contact.html', views.contact, name='contact'),
    path('contact/', views.contact, name='contact_page'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
