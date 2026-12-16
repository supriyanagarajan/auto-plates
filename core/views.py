from django.shortcuts import render
from django.db.models import Avg
from django.db.models import Q
import re
from .forms import CustomerReviewForm
from .models import Service, Product, Scheme, Enquiry, CustomerReview

def home(request):
    products = Product.objects.all()
    services = Service.objects.all()
    return render(request, 'index.html', {
        'products': products,
        'services': services,
    })


def about(request):
    return render(request, 'about.html')

def services(request):
    query = request.GET.get('q', '').strip()
    all_services = Service.objects.all()
    if query:
        all_services = all_services.filter(Q(title__icontains=query) | Q(subtitle__icontains=query) | Q(description__icontains=query) | Q(highlights__icontains=query))
    return render(request, 'services.html', {'services': all_services, 'search_query': query})

def products(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    all_products = Product.objects.all()
    if query:
        all_products = all_products.filter(Q(title__icontains=query) | Q(category__icontains=query) | Q(short_description__icontains=query) | Q(full_description__icontains=query))
    if category:
        all_products = all_products.filter(category=category)
    categories = Product.objects.order_by('category').values_list('category', flat=True).distinct()
    return render(request, 'products.html', {'products': all_products, 'categories': categories, 'search_query': query, 'selected_category': category})

def product_details(request):
    slug = request.GET.get('item', 'textile')
    product = Product.objects.filter(slug=slug).first()
    return render(request, 'product-details.html', {'product': product})

def schemes(request):
    all_schemes = Scheme.objects.all()
    return render(request, 'schemes.html', {'schemes': all_schemes})

def scheme_details(request):
    slug = request.GET.get('scheme', 'needs')
    scheme = Scheme.objects.filter(slug=slug).first()
    return render(request, 'scheme-details.html', {'scheme': scheme})

def contact(request):
    success = False
    quote_error = None
    review_submitted = False
    tracking_result = None
    tracking_error = None
    review_form = CustomerReviewForm()
    if request.method == 'POST':
        if request.POST.get('form_type') == 'tracking':
            reference_code = request.POST.get('reference_code', '').strip()
            phone = request.POST.get('tracking_phone', '').strip()
            try:
                candidate = Enquiry.objects.filter(reference_code=reference_code.upper()).first()
                submitted_phone = re.sub(r'\D', '', phone)
                stored_phone = re.sub(r'\D', '', candidate.phone) if candidate else ''
                if candidate and submitted_phone and stored_phone == submitted_phone:
                    tracking_result = candidate
            except (ValueError, AttributeError):
                pass
            if not tracking_result:
                tracking_error = 'We could not find a matching enquiry. Check the reference number and phone number.'
        elif request.POST.get('form_type') == 'review':
            review_form = CustomerReviewForm(request.POST)
            if review_form.is_valid():
                if review_form.cleaned_data.get('website'):
                    review_form.add_error(None, 'Unable to submit this review. Please try again.')
                else:
                    review_form.save()
                    review_submitted = True
                    review_form = CustomerReviewForm()
        else:
            name = request.POST.get('Name', '')
            phone = request.POST.get('Phone', '')
            company_address = request.POST.get('Company_Address', '')
            district = request.POST.get('District', '')
            enquiry_type = request.POST.get('Enquiry_Type', '').strip()
            enquiry_type = {
                'product': 'Product',
                'service': 'Service',
            }.get(enquiry_type.casefold(), enquiry_type)
            selected_item = request.POST.get('Selected_Item', '')
            dimensions = request.POST.get('Dimensions', '').strip()
            quantity_value = request.POST.get('Quantity', '').strip()
            plating_thickness = request.POST.get('Plating_Thickness', '').strip()
            try:
                quantity = int(quantity_value)
                if quantity < 1:
                    quantity = None
            except (TypeError, ValueError):
                quantity = None
            specs = request.POST.get('Message', '')

            if not dimensions or quantity is None or not plating_thickness:
                quote_error = 'Please enter dimensions, a valid quantity, and the required plating thickness.'
            else:
                enquiry = Enquiry.objects.create(
                    name=name,
                    phone=phone,
                    company_address=company_address,
                    district=district,
                    enquiry_type=enquiry_type,
                    selected_item=selected_item,
                    dimensions=dimensions,
                    quantity=quantity,
                    plating_thickness=plating_thickness,
                    specifications=specs,
                )

                success = True

    all_products = Product.objects.all()
    all_services = Service.objects.all()
    reviews = CustomerReview.objects.filter(is_approved=True)
    review_summary = reviews.aggregate(average=Avg('rating'))
    return render(request, 'contact.html', {
        'success': success,
        'enquiry_reference': enquiry.reference_code if success else None,
        'quote_error': quote_error,
        'review_submitted': review_submitted,
        'review_form': review_form,
        'reviews': reviews,
        'review_count': reviews.count(),
        'average_rating': review_summary['average'],
        'products': all_products,
        'services': all_services,
        'tracking_result': tracking_result,
        'tracking_error': tracking_error,
    })
