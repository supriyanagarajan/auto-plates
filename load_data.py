import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from core.models import Service, Product, Scheme

# 1. Add 2 Services
Service.objects.get_or_create(
    title='Hard Chromium Plating',
    defaults={
        'subtitle': 'Industrial Electroplating',
        'description': 'High-hardness, wear-resistant hard chromium coating up to 500 microns thickness for shafts, rollers, and pistons.',
        'image': 'hard-chrome.png',
        'highlights': 'Max Diameter: 600 mm\nMax Length: 16 Feet\nMax Thickness: 500 Microns\nMax Weight: 5 Tons',
        'order': 1
    }
)

Service.objects.get_or_create(
    title='Industrial Buffing',
    defaults={
        'subtitle': 'Optical Mirror Finishing',
        'description': 'Precision mechanical and cylindrical mirror buffing for ultra-low surface roughness and extended seal life.',
        'image': 'buffing.png',
        'highlights': 'Mirror-grade Ra finish\nPre-plate and post-plate buffing\nCylindrical & flat surface capability',
        'order': 2
    }
)

# 2. Add 8 Products
products_list = [
    ('textile', 'Textile Industry', 'Textile Components', 'textile.png'),
    ('compressor', 'Air & Gas Compressors', 'Compressor Shaft', 'compressor.png'),
    ('pump-sleeve', 'Pumps & Motors', 'Submersible Pump Sleeve', 'pump-sleeve.png'),
    ('rig-piston', 'Drilling & Borewell Rigs', 'Rig Hydraulic Pistons', 'piston.png'),
    ('automobile', 'Automotive Sector', 'Automobile Components', 'automobile.png'),
    ('printing', 'Printing & Packaging', 'Printing Machinery', 'printing.png'),
    ('jewellery-dies', 'Jewellery Manufacturing', 'Jewellery Machine Dies & Spares', 'jewellery.png'),
    ('car-wash-plunger', 'High-Pressure Washing Pumps', 'Car-Wash Plunger', 'car-wash-plunger.png'),
]

for idx, (slug, cat, title, img) in enumerate(products_list, 1):
    Product.objects.get_or_create(
        slug=slug,
        defaults={
            'category': cat,
            'title': title,
            'short_description': f'Precision hard chromium plated and mirror-buffed {title.lower()}.',
            'full_description': f'Industrial-grade hard chromium plating and super-finish buffing for {title.lower()} engineered for maximum wear and corrosion resistance.',
            'image': img,
            'specs': 'High-Hardness Hard Chromium Plating\nOptical Mirror Buffing\nStrict Dimensional Tolerance Control',
            'show_on_home': True,
            'order': idx
        }
    )

# 3. Add 3 Schemes
schemes_list = [
    ('needs', 'NEEDS • Mfg & Service', 'New Entrepreneur Cum Enterprise Development Scheme', '₹10 Lakhs – ₹5 Crore', '25% (Max ₹75 Lakhs)', 'Gen: 10% | Spl: 5%', 'Gen: 21–45 | Spl: 21–55', '+2 / ITI / Diploma / Degree'),
    ('pmegp', 'PMEGP • Mfg & Service', "Prime Minister's Employment Generation Programme", 'Mfg: ₹50L | Service: ₹20L', 'Urban: 15–25% | Rural: 25–35%', 'Gen: 10% | Spl: 5%', 'No Upper Age Limit', '8th Std Pass (Mfg > ₹10L)'),
    ('aabcs', 'AABCS • Mfg & Expansion', 'Annal Ambedkar Business Champions Scheme', 'No Upper Limit', '35% (Up to ₹1.5 Cr)', 'Not Required', 'New: 18–55 | Exp: None', 'Not Required'),
]

for slug, badge, title, cost, sub, own, age, qual in schemes_list:
    Scheme.objects.get_or_create(
        slug=slug,
        defaults={
            'badge': badge,
            'title': title,
            'eligible_sector': 'Mfg. & Service',
            'project_cost': cost,
            'subsidy': sub,
            'own_contribution': own,
            'age_limit': age,
            'qualification': qual,
            'short_summary': f'Government capital subsidy scheme supporting {title}.',
            'full_overview': f'Detailed subsidy support under {title} administered through DIC Coimbatore.',
            'highlights': 'Capital subsidy support\nBank term loan linkage',
            'documents': 'Passport-size photo\nAadhaar & PAN Card\nMachinery GST Quotation\nDetailed Project Report'
        }
    )

print("SUCCESS: 2 Services, 8 Products, and 3 Schemes added to Admin!")
