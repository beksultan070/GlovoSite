
from .models import Category, Store, Contact, ProductCategory, Product
from modeltranslation.translator import TranslationOptions,register

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(Store)
class StoreTranslationOptions(TranslationOptions):
    fields = ('store_name', 'address', 'description', )



@register(ProductCategory)
class ProductCategoryTranslationOptions(TranslationOptions):
    fields = ('product_category_name',)


@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'description',)
