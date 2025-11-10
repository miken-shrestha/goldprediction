from django import template

register = template.Library()

@register.filter
def price_per_gram(tola_price):
    """Convert tola price to gram price"""
    try:
        return round(float(tola_price) / 11.66, 2)
    except (ValueError, TypeError):
        return 0
    