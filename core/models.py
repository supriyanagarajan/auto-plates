from django.db import models

class Service(models.Model):
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='services/')
    highlights = models.TextField(help_text="Enter each bullet point on a new line")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title

    def get_image_url(self):
        if not self.image:
            return ''
        name = str(self.image.name)
        if name in ['hard-chrome.png', 'buffing.png']:
            # Keep the service cards on the checked project images and bypass
            # stale browser copies after the static files are replaced.
            return f'/static/{name}?v=2'
        return self.image.url



class Product(models.Model):
    slug = models.SlugField(unique=True, help_text="e.g. textile, compressor, car-wash-plunger")
    category = models.CharField(max_length=150)
    title = models.CharField(max_length=150)
    short_description = models.TextField(help_text="Shown on Home & Products cards")
    full_description = models.TextField(help_text="Shown on Product Details page")
    image = models.ImageField(upload_to='products/')
    specs = models.TextField(help_text="Enter each specification bullet on a new line")
    show_on_home = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title

    def get_image_url(self):
        if self.image and self.image.name in [
            'textile.png', 'compressor.png', 'pump-sleeve.png', 'piston.png',
            'automobile.png', 'printing.png', 'jewellery.png', 'car-wash-plunger.png'
        ]:
            return f'/static/{self.image.name}'
        return self.image.url if self.image else ''


class Scheme(models.Model):
    slug = models.SlugField(unique=True, help_text="e.g. needs, pmegp, aabcs")
    badge = models.CharField(max_length=100, help_text="e.g. NEEDS • Manufacturing & Service")
    title = models.CharField(max_length=200)
    eligible_sector = models.CharField(max_length=100)
    project_cost = models.CharField(max_length=100)
    subsidy = models.CharField(max_length=100)
    own_contribution = models.CharField(max_length=100)
    age_limit = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    short_summary = models.TextField()
    full_overview = models.TextField()
    highlights = models.TextField(help_text="Enter each eligibility bullet on a new line")
    documents = models.TextField(help_text="Enter each required document on a new line")
    background_image = models.ImageField(upload_to='schemes/', blank=True, null=True)

    def __str__(self):
        return self.title


class Enquiry(models.Model):
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    company_address = models.TextField(blank=True)
    district = models.CharField(max_length=100, blank=True)
    enquiry_type = models.CharField(max_length=50)
    selected_item = models.CharField(max_length=150)
    specifications = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Customer Enquiries"

    def __str__(self):
        return f"{self.name} - {self.selected_item} ({self.phone})"
