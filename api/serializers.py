from rest_framework import serializers
from .models import Order

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['order_number', 'customer_name', 'total_price', 'status', 'created_at', 'id']
        read_only_fields = ['id', 'created_at']
