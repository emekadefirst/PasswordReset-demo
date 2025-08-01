from django.contrib import admin
from .models import User

class UserAdmin(admin.ModelAdmin):
    ordering = ['email']
    list_display = ['email', 'username', 'phone_number', 'is_staff', 'is_verified', 'created_at']
    list_filter = ['is_staff', 'is_superuser', 'is_verified', 'created_at']
    search_fields = ['email', 'username', 'phone_number']
    
   

admin.site.register(User, UserAdmin)
