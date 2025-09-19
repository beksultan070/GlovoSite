from rest_framework import serializers
from .models import (UserProfile, Category, Store, Contact, ProductCategory,
                     Product, Review, Cart, CartItem)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'



class UserProfileOwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']




class CategoryStoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']


class StoreListSerializer(serializers.ModelSerializer):
    category = CategoryStoreSerializer()

    class Meta:
        model = Store
        fields = ['id', 'store_name', 'store_image', 'category']



class CategoryDetailSerializer(serializers.ModelSerializer):
    store_list = StoreListSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['category_name', 'store_list']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['product_name', 'product_image', 'description', 'price',
                  'store', 'free']


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['title', 'phone_number']



class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileOwnerSerializer()

    class Meta:
        model = Review
        fields = ['user', 'stars', 'created_date']



class StoreDetailSerializer(serializers.ModelSerializer):
    category = CategoryStoreSerializer()
    contact = ContactSerializer(many=True, read_only=True)
    product = ProductSerializer(many=True, read_only=True)
    owner = UserProfileOwnerSerializer()
    comment = ReviewSerializer(many=True, read_only=True)



    class Meta:
        model = Store
        fields = ['store_name', 'store_image', 'category', 'description',
                  'address', 'contact', 'product', 'owner','comment', ]



class ProductCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = '__all__'



class StoreCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__'



class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(),
                                                    write_only=True,
                                                    source='product')


    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_id', 'quantity']




class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items']


