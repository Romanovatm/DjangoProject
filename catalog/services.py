from django.core.cache import cache

from .models import Product

def get_products_by_category(category_id):
    """Возвращает продукты по категории"""
    key = f'category_{category_id}'
    products = cache.get(key)

    if products is not None:
        return products

    products = Product.objects.filter(category_id=category_id)
    cache.set(key, products, 60 * 15)
    return products


def get_products_from_cache():
    """Возвращает опубликованные продукты из кеша Redis или из бд"""
    key = 'products_list'
    products = cache.get(key)

    if products is not None:
        return products

    products = Product.objects.filter(is_published=True)
    cache.set(key, products, 60 * 15)
    return products
