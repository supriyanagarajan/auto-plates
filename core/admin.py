from django.contrib import admin
from .models import Service, Product, Scheme, Enquiry

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle', 'order')
    list_editable = ('order',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'show_on_home', 'order')
    list_editable = ('show_on_home', 'order')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Scheme)
class SchemeAdmin(admin.ModelAdmin):
    list_display = ('title', 'badge', 'project_cost', 'subsidy')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'district', 'enquiry_type', 'selected_item', 'created_at', 'is_resolved')
    list_filter = ('enquiry_type', 'is_resolved', 'created_at')
    list_editable = ('is_resolved',)
