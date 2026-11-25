
from django import forms
from .models import Album, GalleryImage


class AlbumForm(forms.ModelForm):

    class Meta:
        model = Album
        fields = ['name', 'category', 'address', 'description']


class GalleryImageForm(forms.ModelForm):

    image_file = forms.ImageField(label="Select Image")

    class Meta:
        model = GalleryImage
        fields = ['album']

        widgets = {
            'album': forms.Select(
                attrs={'class': 'form-control'}
            ),
        }
