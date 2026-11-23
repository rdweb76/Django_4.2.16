
from django import forms
from .models import GalleryImage


CATEGORY_CHOICES = [
    ('', 'Select Category'),
    ('Bridal', 'Bridal Makeup'),
    ('Engagement', 'Engagement'),
    ('Party', 'Party Makeup'),
    ('Outfit', 'Outfit (Lehenga/Sherwani)'),
]


class GalleryImageForm(forms.ModelForm):

    image_file = forms.ImageField(label="Select Image")

    category = forms.ChoiceField(
        choices=CATEGORY_CHOICES,
        widget=forms.Select(
            attrs={'class': 'form-control'}
        )
    )

    class Meta:
        model = GalleryImage

        fields = ['title', 'category', 'address']

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Title'
                }
            ),

            'address': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Location/Address'
                }
            ),
        }
