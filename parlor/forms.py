from django import forms
from .models import GalleryImage

class GalleryImageForm(forms.ModelForm):
    # इमेज अपलोड करने के लिए फाइल फील्ड (जो सीधे लोकल सेव नहीं होगी, बल्कि स्क्रिप्ट पर जाएगी)
    image_file = forms.ImageField(label="Select Image")

    class Meta:
        model = GalleryImage
        fields = ['title', 'category', 'address']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Title'}),
            'category': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Bridal, Makeup, Outfit'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Location/Address'}),
        }