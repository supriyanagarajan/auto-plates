from django.contrib import admin
from .models import Service, Product, Scheme, Enquiry, CustomerReview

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
    list_display = ('reference_code', 'name', 'phone', 'district', 'enquiry_type', 'selected_item', 'quantity', 'status', 'created_at')
    list_filter = ('enquiry_type', 'status', 'created_at')
    search_fields = ('reference_code', 'name', 'phone', 'selected_item')
    list_editable = ('status',)


@admin.register(CustomerReview)
class CustomerReviewAdmin(admin.ModelAdmin):
    list_display = ('name', 'rating', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'rating', 'created_at')
    list_editable = ('is_approved',)
    search_fields = ('name', 'review')
