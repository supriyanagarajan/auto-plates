# Deploying Auto Plates

The GitHub Pages address serves the standalone HTML files in the repository root. It cannot run Django, so contact submissions, review moderation, and enquiry tracking are only available from the Django app.

## Render setup

1. Create a persistent PostgreSQL database with a provider you control. Do not use Render's free PostgreSQL for customer enquiries: Render says its free databases expire after 30 days.
2. In Render, create a Blueprint from this GitHub repository using `render.yaml`.
3. When asked for `DATABASE_URL`, enter the PostgreSQL connection URL. Render generates `DJANGO_SECRET_KEY`; the Blueprint sets production host, HTTPS, and CSRF settings.
4. Wait for the web service deploy to finish. Its `onrender.com` address is the Django site. Open `/contact.html` to submit an enquiry, leave a review, and track an enquiry.
5. Create an admin account from the Render Shell with `python manage.py createsuperuser`. Review submissions require approval in Django Admin before they appear publicly.

The web service is configured on Render's free web plan, which can spin down while idle. The database is intentionally not created by the Blueprint, so production records are not silently placed on an expiring database or the web service's temporary filesystem.
