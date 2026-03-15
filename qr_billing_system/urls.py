from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('scanner/', TemplateView.as_view(template_name='scanner.html'), name='scanner'),
    path('product/<str:qr_code>/', TemplateView.as_view(template_name='product.html'), name='product_detail'),
    path('cart/', TemplateView.as_view(template_name='cart.html'), name='cart'),
]
