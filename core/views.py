from django.shortcuts import render, get_object_or_404
from .models import Service, Product, Scheme, Enquiry

def home(request):
    products = Product.objects.filter(show_on_home=True)
    services = Service.objects.all()
    return render(request, 'index.html', {'products': products, 'services': services})

def about(request):
    return render(request, 'about.html')

def services(request):
    all_services = Service.objects.all()
    return render(request, 'services.html', {'services': all_services})

def products(request):
    all_products = Product.objects.all()
    return render(request, 'products.html', {'products': all_products})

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
    if request.method == 'POST':
        Enquiry.objects.create(
            name=request.POST.get('Name', ''),
            phone=request.POST.get('Phone', ''),
            enquiry_type=request.POST.get('Enquiry_Type', ''),
            selected_item=request.POST.get('Selected_Item', ''),
            specifications=request.POST.get('Message', ''),
        )
        success = True
    all_products = Product.objects.all()
    all_services = Service.objects.all()
    return render(request, 'contact.html', {
        'success': success,
        'products': all_products,
        'services': all_services,
    })
