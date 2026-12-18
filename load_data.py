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
        'description': 'We apply a wear-resistant hard chromium coating up to 500 microns thick to shafts, rollers, and pistons.',
        'image': 'hard-chrome.png',
        'highlights': 'Maximum diameter: 600 mm\nMaximum length: 16 feet\nMaximum coating thickness: 500 microns\nMaximum workpiece weight: 5 tons',
        'order': 1
    }
)

Service.objects.get_or_create(
    title='Industrial Buffing',
    defaults={
        'subtitle': 'Optical Mirror Finishing',
        'description': 'Precision mechanical and cylindrical mirror buffing for ultra-low surface roughness and extended steel life.',
        'image': 'buffing.png',
        'highlights': 'Mirror-grade surface finish\nPre- and post-plating buffing\nCylindrical and flat-surface capability',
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
    component_names = {
        'textile': 'textile components',
        'compressor': 'compressor shafts',
        'pump-sleeve': 'submersible pump sleeves',
        'rig-piston': 'rig hydraulic pistons',
        'automobile': 'automobile components',
        'printing': 'printing machinery components',
        'jewellery-dies': 'jewellery machine dies and spares',
        'car-wash-plunger': 'car-wash pump plungers',
    }
    components = component_names[slug]
    Product.objects.get_or_create(
        slug=slug,
        defaults={
            'category': cat,
            'title': title,
            'short_description': f'Precision hard-chromium plating and mirror buffing for {components}.',
            'full_description': f'We apply hard-chromium plating and precision buffing to {components} to improve wear and corrosion resistance.',
            'image': img,
            'specs': 'Hard-chromium plating\nMirror-finish buffing\nDimensional tolerance control',
            'show_on_home': True,
            'order': idx
        }
    )

# 3. Add 3 Schemes
schemes_list = [
    ('needs', 'NEEDS | Manufacturing & Service', 'New Entrepreneur-cum-Enterprise Development Scheme', '\u20b910 lakh - \u20b95 crore', '25% (maximum \u20b975 lakh)', 'General: 10% | Special: 5%', 'General: 21-45 | Special: 21-55', '+2 / ITI / Diploma / Degree'),
    ('pmegp', 'PMEGP | Manufacturing & Service', "Prime Minister's Employment Generation Programme", 'Manufacturing: \u20b950 lakh | Service: \u20b920 lakh', 'Urban: 15-25% | Rural: 25-35%', 'General: 10% | Special: 5%', 'No upper age limit', '8th standard pass (manufacturing project above \u20b910 lakh)'),
    ('aabcs', 'AABCS | Manufacturing & Expansion', 'Annal Ambedkar Business Champions Scheme', 'No upper limit', '35% (up to \u20b91.5 crore)', 'Not required', 'New units: 18-55 | Expansion: no upper age limit', 'Not required'),
]

for slug, badge, title, cost, sub, own, age, qual in schemes_list:
    Scheme.objects.get_or_create(
        slug=slug,
        defaults={
            'badge': badge,
            'title': title,
            'eligible_sector': 'Manufacturing & Service',
            'project_cost': cost,
            'subsidy': sub,
            'own_contribution': own,
            'age_limit': age,
            'qualification': qual,
            'short_summary': f'Explore eligibility and application details for the {title}.',
            'full_overview': f'This page summarizes subsidy information for the {title} and its administration through the District Industries Centre (DIC), Coimbatore.',
            'highlights': 'Capital subsidy support\nBank term loan linkage',
            'documents': 'Passport-size photograph\nAadhaar and PAN cards\nGST quotation for machinery\nDetailed project report'
        }
    )

print("SUCCESS: 2 Services, 8 Products, and 3 Schemes added to Admin!")
