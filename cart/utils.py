def calculate_cart_total(cart, movies_in_cart):
    total = 0
    for movie in movies_in_cart:
        # Use get() to avoid KeyError if movie.id not in cart
        quantity = int(cart.get(str(movie.id), 0))
        total += movie.price * quantity
    return total
