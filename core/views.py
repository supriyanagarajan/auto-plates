from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .models import Service, Product, Scheme, Enquiry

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
        specs = request.POST.get('Message', '')

        Enquiry.objects.create(
            name=name,
            phone=phone,
            company_address=company_address,
            district=district,
            enquiry_type=enquiry_type,
            selected_item=selected_item,
            specifications=specs,
        )

        subject = f"New Website Enquiry: {selected_item} - from {name}"
        email_body = (
            f"New Customer Enquiry Received on Auto Plates Website:\n\n"
            f"Customer Name: {name}\n"
            f"Phone / WhatsApp: {phone}\n"
            f"Company Address: {company_address}\n"
            f"District: {district}\n"
            f"Enquiry Type: {enquiry_type}\n"
            f"Service / Product: {selected_item}\n"
            f"Specifications: {specs}\n"
        )
        try:
            send_mail(
                subject,
                email_body,
                settings.DEFAULT_FROM_EMAIL,
                ['autoplatescbe@gmail.com'],
                fail_silently=False,
            )
        except Exception as e:
            print("Email notice:", e)

        success = True

    all_products = Product.objects.all()
    all_services = Service.objects.all()
    return render(request, 'contact.html', {
        'success': success,
        'products': all_products,
        'services': all_services,
    })
