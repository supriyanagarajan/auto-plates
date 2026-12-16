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
            return '/static/hard-chrome.png'
        name = str(self.image.name)
        if 'buffing' in name.lower():
            return '/static/buffing.png'
        if 'hard-chrome' in name.lower() or 'chrome' in name.lower():
            return '/static/hard-chrome.png'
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
    STATUS_CHOICES = [
        ('received', 'Received'),
        ('reviewing', 'Reviewing'),
        ('quote_sent', 'Quote sent'),
        ('in_progress', 'In progress'),
        ('completed', 'Completed'),
        ('closed', 'Closed'),
    ]
    reference_code = models.CharField(max_length=24, unique=True, editable=False, blank=True)
    name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    email = models.EmailField(blank=True)
    company_address = models.TextField(blank=True)
    district = models.CharField(max_length=100, blank=True)
    enquiry_type = models.CharField(max_length=50)
    selected_item = models.CharField(max_length=150)
    dimensions = models.CharField(max_length=200, blank=True)
    quantity = models.PositiveIntegerField(blank=True, null=True)
    plating_thickness = models.CharField(max_length=100, blank=True)
    specifications = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='received')

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Customer Enquiries"

    def __str__(self):
        return f"{self.name} - {self.selected_item} ({self.phone})"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)
        if is_new and not self.reference_code:
            self.reference_code = f"AP-{self.created_at.year}-{self.pk:06d}"
            super().save(update_fields=['reference_code'])


class CustomerReview(models.Model):
    name = models.CharField(max_length=100)
    rating = models.PositiveSmallIntegerField(choices=[(value, f"{value} star{'s' if value != 1 else ''}") for value in range(1, 6)])
    review = models.TextField(max_length=2000)
    is_approved = models.BooleanField(default=False, help_text='Only approved reviews appear on the website.')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Customer review'
        verbose_name_plural = 'Customer reviews'

    def __str__(self):
        return f"{self.name} - {self.rating}/5"
