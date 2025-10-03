from django import template

register = template.Library()

@register.filter
def get_quantity(cart, movie_id):
    # Make sure movie_id is a string, because session keys are strings
    return cart.get(str(movie_id), 0)
