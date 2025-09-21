from django.contrib import admin
from .models import Category, Watch

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']  
    search_fields = ['name'] 

@admin.register(Watch)
class WatchAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'price', 'is_available', 'owner', 'created_at']
    list_filter = ['brand', 'is_available', 'category'] 
    search_fields = ['name', 'description'] 
    list_editable = ['price', 'is_available']  
    
    def save_model(self, request, obj, form, change):
        if not obj.owner_id:
            obj.owner = request.user
        super().save_model(request, obj, form, change)