from django.urls import path
from .views import (
    OrderList, OrderView, OrderCreate,
    OrderUpdate, OrderDelete, OrderListCreate, OrderDetail
)

urlpatterns = [
    path('orders/', OrderList, name='order-list'),
    path('orders/<int:pk>/', OrderView, name='order-detail'),
    path('orders/create/', OrderCreate, name='order-create'),
    path('orders/update/<int:pk>/', OrderUpdate, name='order-update'),
    path('orders/delete/<int:pk>/', OrderDelete, name='order-delete'),
    path('orders-list-create/', OrderListCreate, name='order-list-create'),
    path('orders-detail/<int:pk>/', OrderDetail, name='order-detail-crud'),
]
