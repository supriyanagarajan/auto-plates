from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_polish_site_copy'),
    ]

    operations = [
        migrations.AlterField(
            model_name='scheme',
            name='badge',
            field=models.CharField(
                help_text='e.g. NEEDS • Manufacturing & Service',
                max_length=100,
            ),
        ),
    ]
