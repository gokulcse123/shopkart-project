from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Product, Cart, Favourite


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'name', 'status_badge', 'created_at', 'quick_actions')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)

    @admin.display(description='Preview')
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 48px; height: 48px; object-fit: cover; border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.15);" />',
                obj.image.url
            )
        return format_html('<span class="badge bg-secondary">No Image</span>')

    @admin.display(description='Status')
    def status_badge(self, obj):
        if obj.status:
            return format_html('<span class="badge badge-warning text-dark"><i class="fas fa-eye-slash me-1"></i> Hidden</span>')
        return format_html('<span class="badge badge-success"><i class="fas fa-check-circle me-1"></i> Visible</span>')

    @admin.display(description='Actions')
    def quick_actions(self, obj):
        change_url = f"/admin/shop/category/{obj.pk}/change/"
        delete_url = f"/admin/shop/category/{obj.pk}/delete/"
        return format_html(
            '<div class="btn-group btn-group-sm" role="group">'
            '<a href="{}" class="btn btn-sm btn-outline-primary py-1 px-2" title="Edit Category"><i class="fas fa-pen"></i></a>'
            '<a href="{}" class="btn btn-sm btn-outline-danger py-1 px-2 ms-1" title="Delete Category" onclick="return confirm(\'Do you want to delete category: {}?\');"><i class="fas fa-trash"></i></a>'
            '</div>',
            change_url,
            delete_url,
            obj.name
        )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'image_preview',
        'name',
        'category',
        'vendor',
        'formatted_price',
        'quantity',
        'stock_badge',
        'trending_badge',
        'status_badge',
        'quick_actions'
    )
    list_filter = ('category', 'trending', 'status', 'created_at')
    search_fields = ('name', 'vendor', 'category__name', 'description')
    list_editable = ('quantity',)
    list_per_page = 20
    ordering = ('-created_at',)

    @admin.display(description='Photo')
    def image_preview(self, obj):
        if obj.product_image:
            return format_html(
                '<img src="{}" style="width: 48px; height: 48px; object-fit: contain; background: #f8fafc; padding: 2px; border-radius: 8px; border: 1px solid #e2e8f0;" />',
                obj.product_image.url
            )
        return format_html('<span class="badge bg-secondary">No Photo</span>')

    @admin.display(description='Price')
    def formatted_price(self, obj):
        selling = f"Rs. {int(obj.selling_price)}"
        original = f"Rs. {int(obj.original_price)}"
        return format_html(
            '<div style="font-weight: 700; color: #1e293b;">{} <span style="text-decoration: line-through; color: #94a3b8; font-size: 0.78rem;">{}</span></div>',
            selling,
            original
        )

    @admin.display(description='Stock')
    def stock_badge(self, obj):
        if obj.quantity <= 0:
            return format_html('<span class="badge badge-danger">Out of Stock</span>')
        elif obj.quantity < 5:
            return format_html('<span class="badge badge-warning text-dark">Low ({} left)</span>', obj.quantity)
        return format_html('<span class="badge badge-success">In Stock ({})</span>', obj.quantity)

    @admin.display(description='Trending')
    def trending_badge(self, obj):
        if obj.trending:
            return format_html('<span class="badge badge-primary"><i class="fas fa-fire me-1"></i> Trending</span>')
        return format_html('<span class="badge badge-light text-muted">Standard</span>')

    @admin.display(description='Status')
    def status_badge(self, obj):
        if obj.status:
            return format_html('<span class="badge badge-secondary">Hidden</span>')
        return format_html('<span class="badge badge-success">Active</span>')

    @admin.display(description='Actions')
    def quick_actions(self, obj):
        change_url = f"/admin/shop/product/{obj.pk}/change/"
        delete_url = f"/admin/shop/product/{obj.pk}/delete/"
        return format_html(
            '<div class="btn-group btn-group-sm" role="group">'
            '<a href="{}" class="btn btn-sm btn-outline-primary py-1 px-2" title="Edit Product"><i class="fas fa-pen"></i></a>'
            '<a href="{}" class="btn btn-sm btn-outline-danger py-1 px-2 ms-1" title="Delete Product" onclick="return confirm(\'Do you want to delete product: {}?\');"><i class="fas fa-trash"></i></a>'
            '</div>',
            change_url,
            delete_url,
            obj.name
        )


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'product_qty', 'unit_price', 'total_display', 'created_at', 'quick_actions')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'user__email', 'product__name')
    ordering = ('-created_at',)

    @admin.display(description='Unit Price')
    def unit_price(self, obj):
        return f"Rs. {int(obj.product.selling_price)}"

    @admin.display(description='Total Amount')
    def total_display(self, obj):
        return format_html('<strong>Rs. {}</strong>', int(obj.total_cost))

    @admin.display(description='Actions')
    def quick_actions(self, obj):
        delete_url = f"/admin/shop/cart/{obj.pk}/delete/"
        return format_html(
            '<a href="{}" class="btn btn-sm btn-outline-danger py-1 px-2" title="Delete Cart Item" onclick="return confirm(\'Do you want to delete this cart item?\');"><i class="fas fa-trash"></i></a>',
            delete_url
        )


@admin.register(Favourite)
class FavouriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'created_at', 'quick_actions')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'product__name')
    ordering = ('-created_at',)

    @admin.display(description='Actions')
    def quick_actions(self, obj):
        delete_url = f"/admin/shop/favourite/{obj.pk}/delete/"
        return format_html(
            '<a href="{}" class="btn btn-sm btn-outline-danger py-1 px-2" title="Delete Wishlist Item" onclick="return confirm(\'Do you want to delete this wishlist item?\');"><i class="fas fa-trash"></i></a>',
            delete_url
        )