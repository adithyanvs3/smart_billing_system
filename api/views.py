from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.shortcuts import get_object_or_404
from products.models import Product
from cart.models import Cart
from billing.models import Transaction
from .serializers import ProductSerializer, CartSerializer, TransactionSerializer
from django.db.models import Sum, F
from recommendation.engine import get_recommendations

class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

class ProductDetailView(APIView):
    permission_classes = [AllowAny]
    def get(self, request, qr_code):
        product = get_object_or_404(Product, qr_code=qr_code)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

class CartItemAddView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        product = get_object_or_404(Product, id=product_id)
        
        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity}
        )
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
            
        return Response({'status': 'Item added to cart'}, status=status.HTTP_200_OK)

class CartListView(generics.ListAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

class BillGenerateView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        cart_items = Cart.objects.filter(user=request.user)
        if not cart_items.exists():
            return Response({'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Calculate total
        total = sum(item.product.price * item.quantity for item in cart_items)
        
        # Create transaction
        transaction = Transaction.objects.create(user=request.user, total_amount=total)
        
        # Clear cart
        cart_items.delete()
        
        return Response({'status': 'Bill generated', 'transaction_id': transaction.id, 'total_amount': total}, status=status.HTTP_201_CREATED)

class RecommendationView(APIView):
    permission_classes = [AllowAny]
    def get(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        recommended_products = get_recommendations(product.id)
        serializer = ProductSerializer(recommended_products, many=True)
        return Response(serializer.data)
