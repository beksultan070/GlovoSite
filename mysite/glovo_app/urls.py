from rest_framework.routers import DefaultRouter
from .views import (
          UserProfileViewSet, CategoryListAPIView, CategoryDetailAPIView,
          StoreListAPIView, StoreDetailAPIView, ContactViewSet,
          ProductCategoryViewSet, ProductViewSet,
          ReviewViewSet, CartViewSet, CartItemViewSet,
          StoreCreateAPIView, StoreEditAPIView, RegisterView,
          CustomLoginView, LogoutView
)
from django.urls import path, include


router = DefaultRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'contact', ContactViewSet)
router.register(r'product_categories', ProductCategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'reviews', ReviewViewSet)
#router.register(r'carts', CartViewSet)
#router.register(r'cart_items', CartItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('store/', StoreListAPIView.as_view(), name='store_list'),
    path('store/<int:pk>/', StoreDetailAPIView.as_view(), name='store_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('store/create/', StoreCreateAPIView.as_view(), name='store_create'),
    path('store/create/<int:pk>/', StoreEditAPIView.as_view(), name='store_edit'),
    path('cart/', CartViewSet.as_view(), name='cart_detail'),
    path('cart_items/', CartItemViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('cart_items/<int:pk>/', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'}))
]