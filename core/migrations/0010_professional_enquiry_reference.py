from django.db import migrations, models


def assign_professional_references(apps, schema_editor):
    Enquiry = apps.get_model('core', 'Enquiry')
    database = schema_editor.connection.alias
    enquiries = Enquiry.objects.using(database).only('pk', 'created_at').iterator()
    for enquiry in enquiries:
        Enquiry.objects.using(database).filter(pk=enquiry.pk).update(
            reference_code=f'AP-{enquiry.created_at.year}-{enquiry.pk:06d}'
        )


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0009_customer_enquiry_tracking'),
    ]

    operations = [
        migrations.AlterField(
            model_name='enquiry',
            name='reference_code',
            field=models.CharField(blank=True, editable=False, max_length=24),
        ),
        migrations.RunPython(assign_professional_references, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='enquiry',
            name='reference_code',
            field=models.CharField(blank=True, editable=False, max_length=24, unique=True),
        ),
    ]
