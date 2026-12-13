from django.db import migrations


PRODUCT_COPY = {
    'textile': (
        'Precision hard-chromium plating and mirror buffing for textile components.',
        'We apply hard-chromium plating and precision buffing to textile components to improve wear and corrosion resistance.',
    ),
    'compressor': (
        'Precision hard-chromium plating and mirror buffing for compressor shafts.',
        'We apply hard-chromium plating and precision buffing to compressor shafts to improve wear and corrosion resistance.',
    ),
    'pump-sleeve': (
        'Precision hard-chromium plating and mirror buffing for submersible pump sleeves.',
        'We apply hard-chromium plating and precision buffing to submersible pump sleeves to improve wear and corrosion resistance.',
    ),
    'rig-piston': (
        'Precision hard-chromium plating and mirror buffing for rig hydraulic pistons.',
        'We apply hard-chromium plating and precision buffing to rig hydraulic pistons to improve wear and corrosion resistance.',
    ),
    'automobile': (
        'Precision hard-chromium plating and mirror buffing for automobile components.',
        'We apply hard-chromium plating and precision buffing to automobile components to improve wear and corrosion resistance.',
    ),
    'printing': (
        'Precision hard-chromium plating and mirror buffing for printing machinery components.',
        'We apply hard-chromium plating and precision buffing to printing machinery components to improve wear and corrosion resistance.',
    ),
    'jewellery-dies': (
        'Precision hard-chromium plating and mirror buffing for jewellery machine dies and spares.',
        'We apply hard-chromium plating and precision buffing to jewellery machine dies and spares to improve wear and corrosion resistance.',
    ),
    'car-wash-plunger': (
        'Precision hard-chromium plating and mirror buffing for car-wash pump plungers.',
        'We apply hard-chromium plating and precision buffing to car-wash pump plungers to improve wear and corrosion resistance.',
    ),
}


def polish_site_copy(apps, schema_editor):
    Product = apps.get_model('core', 'Product')
    Service = apps.get_model('core', 'Service')
    Scheme = apps.get_model('core', 'Scheme')

    for slug, (short_description, full_description) in PRODUCT_COPY.items():
        Product.objects.filter(slug=slug).update(
            short_description=short_description,
            full_description=full_description,
            specs=(
                'Hard-chromium plating\n'
                'Mirror-finish buffing\n'
                'Dimensional tolerance control'
            ),
        )

    Service.objects.filter(title='Hard Chromium Plating').update(
        description='We apply a wear-resistant hard chromium coating up to 500 microns thick to shafts, rollers, and pistons.',
        highlights=(
            'Maximum diameter: 600 mm\n'
            'Maximum length: 16 feet\n'
            'Maximum coating thickness: 500 microns\n'
            'Maximum workpiece weight: 5 tons'
        ),
    )
    Service.objects.filter(title='Industrial Buffing').update(
        highlights=(
            'Mirror-grade surface finish\n'
            'Pre- and post-plating buffing\n'
            'Cylindrical and flat-surface capability'
        ),
    )

    scheme_copy = {
        'needs': ('NEEDS | Manufacturing & Service', 'New Entrepreneur-cum-Enterprise Development Scheme'),
        'pmegp': ('PMEGP | Manufacturing & Service', "Prime Minister's Employment Generation Programme"),
        'aabcs': ('AABCS | Manufacturing & Expansion', 'Annal Ambedkar Business Champions Scheme'),
    }
    for slug, (badge, title) in scheme_copy.items():
        Scheme.objects.filter(slug=slug).update(
            badge=badge,
            title=title,
            short_summary=f'Explore eligibility and application details for the {title}.',
            full_overview=(
                f'This page summarizes subsidy information for the {title} '
                'and its administration through the District Industries Centre (DIC), Coimbatore.'
            ),
            documents=(
                'Passport-size photograph\n'
                'Aadhaar and PAN cards\n'
                'GST quotation for machinery\n'
                'Detailed project report'
            ),
        )


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_normalize_enquiry_types'),
    ]

    operations = [
        migrations.RunPython(polish_site_copy, migrations.RunPython.noop),
    ]
