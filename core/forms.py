from django import forms

from .models import CustomerReview


class CustomerReviewForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'tabindex': '-1',
        'autocomplete': 'off',
        'aria-hidden': 'true',
    }))

    class Meta:
        model = CustomerReview
        fields = ['name', 'rating', 'review']
        widgets = {
            'name': forms.TextInput(attrs={
                'autocomplete': 'name',
                'placeholder': 'Your name',
                'maxlength': 100,
            }),
            'review': forms.Textarea(attrs={
                'placeholder': 'Share your experience with Auto Plates',
                'rows': 4,
                'maxlength': 2000,
            }),
        }

    rating = forms.TypedChoiceField(
        choices=[(value, str(value)) for value in range(1, 6)],
        coerce=int,
        widget=forms.RadioSelect,
        empty_value=None,
        error_messages={'required': 'Please select a star rating.'},
    )
