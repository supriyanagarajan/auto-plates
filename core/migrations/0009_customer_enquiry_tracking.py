import uuid
from django.db import migrations, models


def populate_reference_codes(apps, schema_editor):
    Enquiry = apps.get_model('core', 'Enquiry')
    database = schema_editor.connection.alias
    for enquiry in Enquiry.objects.using(database).filter(reference_code__isnull=True).iterator():
        Enquiry.objects.using(database).filter(pk=enquiry.pk).update(reference_code=uuid.uuid4())


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0008_customerreview_is_approved_enquiry_dimensions_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='enquiry',
            name='email',
            field=models.EmailField(blank=True, max_length=254),
        ),
        migrations.AddField(
            model_name='enquiry',
            name='status',
            field=models.CharField(choices=[('received', 'Received'), ('reviewing', 'Reviewing'), ('quote_sent', 'Quote sent'), ('in_progress', 'In progress'), ('completed', 'Completed'), ('closed', 'Closed')], default='received', max_length=20),
        ),
        migrations.AddField(
            model_name='enquiry',
            name='reference_code',
            field=models.UUIDField(blank=True, null=True),
        ),
        migrations.RunPython(
            code=populate_reference_codes,
            reverse_code=migrations.RunPython.noop,
        ),
        migrations.AlterField(
            model_name='enquiry',
            name='reference_code',
            field=models.UUIDField(default=uuid.uuid4, editable=False, unique=True),
        ),
    ]
