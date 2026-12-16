from django.db import migrations


PRODUCT_DESCRIPTIONS = {
    'textile': (
        'Hard-chromium-plated rollers, thread guides, and spinning and weaving '
        'machine shafts for continuous, high-speed operation.'
    ),
    'compressor': (
        'Precision-ground, hard-chromium-plated compressor shafts designed to '
        'reduce seal friction and extend service life.'
    ),
    'pump-sleeve': (
        'Corrosion-resistant, mirror-buffed pump sleeves that protect motor '
        'shafts from sand abrasion and continuous underwater wear.'
    ),
    'rig-piston': (
        'Heavy-duty, hard-chromium-plated hydraulic piston rods designed for '
        'high pressure, impact loads, and harsh field conditions.'
    ),
    'automobile': (
        'Precision hard-chromed shock absorber rods, pins, valves, and engine '
        'and transmission components made to meet OEM tolerances.'
    ),
    'printing': (
        'Ultra-smooth, mirror-buffed chrome cylinders and impression rollers '
        'that deliver uniform ink transfer and scratch-free printing.'
    ),
    'jewellery-dies': (
        'Mirror-finished, hard-chromium-plated dies, rollers, and precision '
        'spares for a bright finish on gold and silver jewellery.'
    ),
    'car-wash-plunger': (
        'Mirror-buffed, hard-chromium-plated pump plungers designed to resist '
        'high-pressure water, detergents, and wear from continuous '
        'reciprocating motion.'
    ),
}


def sync_product_descriptions(apps, schema_editor):
    Product = apps.get_model('core', 'Product')
    for slug, description in PRODUCT_DESCRIPTIONS.items():
        Product.objects.filter(slug=slug).update(short_description=description)


class Migration(migrations.Migration):
    dependencies = [('core', '0005_polish_scheme_badge_help_text')]

    operations = [
        migrations.RunPython(sync_product_descriptions, migrations.RunPython.noop),
    ]
