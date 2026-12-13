from django.db import migrations


def normalize_enquiry_types(apps, schema_editor):
    Enquiry = apps.get_model('core', 'Enquiry')
    Enquiry.objects.filter(enquiry_type__iexact='product').update(enquiry_type='Product')
    Enquiry.objects.filter(enquiry_type__iexact='service').update(enquiry_type='Service')


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0002_enquiry_company_address_district'),
    ]

    operations = [
        migrations.RunPython(normalize_enquiry_types, migrations.RunPython.noop),
    ]
