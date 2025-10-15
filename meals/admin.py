from django.contrib import admin
from .models import Category, Meal
from django.utils.html import format_html

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'image_tag')  # show image preview in list
    fields = ('name', 'image')            # editable fields

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 80px; height: 80px; object-fit: cover;" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Image Preview'

@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'image_tag')
    fields = ('category', 'name', 'description', 'price', 'image')

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 80px; height: 80px; object-fit: cover;" />', obj.image.url)
        return "-"
    image_tag.short_description = 'Image Preview'
