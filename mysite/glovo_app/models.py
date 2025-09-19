from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models import BooleanField
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    ROLE_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner'),
    ('courier', 'courier')
    )
    role = models.CharField(choices=ROLE_CHOICES, default='client', max_length=32)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name


class Store(models.Model):
    store_name = models.CharField(max_length=32)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='store_list')
    store_image = models.ImageField(upload_to='store_images/')
    address = models.CharField(max_length=50)
    description = models.TextField()
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='owner')

    def __str__(self):
        return self.store_name


class Contact(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='contact')
    title = models.CharField(max_length=30)
    phone_number = PhoneNumberField()

    def __str__(self):
        return f'{self.title}, {self.phone_number}'


class ProductCategory(models.Model):
    product_category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.product_category_name



class Product(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='product')
    product_category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    description = models.TextField()
    product_image = models.ImageField(upload_to='product_images/')
    price = models.DecimalField(max_digits=7, decimal_places=2)
    free = BooleanField()

    def __str__(self):
        return self.product_name



class Review(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='comment')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user')
    stars = models.IntegerField(validators=[MinValueValidator(1),
                                            MaxValueValidator(6)])
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user}, {self.stars}'


class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f'{self.product}, {self.quantity}'





