from django.urls import path
from .views import (
    ProductListView, ProductDetailView, CartItemAddView,
    CartListView, BillGenerateView, RecommendationView
)

urlpatterns = [
    path('products/', ProductListView.as_view(), name='product-list'),
    path('product/<str:qr_code>/', ProductDetailView.as_view(), name='product-detail'),
    path('cart/add/', CartItemAddView.as_view(), name='cart-add'),
    path('cart/', CartListView.as_view(), name='cart-list'),
    path('bill/', BillGenerateView.as_view(), name='bill-generate'),
    path('recommend/<int:product_id>/', RecommendationView.as_view(), name='recommendation'),
]
