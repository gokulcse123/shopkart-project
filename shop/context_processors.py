from .models import Category, Cart, Favourite

def common_context(request):
    categories = Category.objects.filter(status=0)
    cart_count = 0
    fav_count = 0
    if request.user.is_authenticated:
        cart_count = Cart.objects.filter(user=request.user).count()
        fav_count = Favourite.objects.filter(user=request.user).count()
    return {
        'nav_categories': categories,
        'cart_count': cart_count,
        'fav_count': fav_count,
    }
