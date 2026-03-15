import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "qr_billing_system.settings")
django.setup()

from products.models import Product

products_data = [
    {
        "name": "Smart Watch Pro",
        "category": "Electronics",
        "price": 199.99,
        "description": "A high feature smart watch with heart rate and GPS tracking.",
        "qr_code": "QR1001"
    },
    {
        "name": "Wireless Earbuds",
        "category": "Electronics",
        "price": 89.99,
        "description": "Noise-cancelling true wireless earbuds with long battery life.",
        "qr_code": "QR1002"
    },
    {
        "name": "Organic Coffee House Blend",
        "category": "Groceries",
        "price": 14.99,
        "description": "Rich and smooth medium roast coffee beans.",
        "qr_code": "QR2001"
    },
    {
        "name": "Bluetooth Speaker Mini",
        "category": "Electronics",
        "price": 49.99,
        "description": "Compact and powerful portable bluetooth speaker.",
        "qr_code": "QR1003"
    }
]

for item in products_data:
    Product.objects.get_or_create(qr_code=item["qr_code"], defaults=item)

print("Sample products seeded successfully.")
