
from django.db import models


class Album(models.Model):

    CATEGORY_CHOICES = [
        ('Bridal', 'Bridal Makeup'),
        ('Engagement', 'Engagement'),
        ('Party', 'Party Makeup'),
        ('Outfit', 'Outfit (Lehenga/Sherwani)'),
    ]

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Bridal'
    )

    address = models.CharField(
        max_length=200,
        blank=True
    )

    description = models.TextField(
        blank=True
    )

    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name


class GalleryImage(models.Model):

    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name='images',
        null=True,
        blank=True
    )

    category = models.CharField(
        max_length=50,
        choices=Album.CATEGORY_CHOICES,
        default='Bridal'
    )

    image_url = models.URLField(max_length=500)

    uploaded_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.album.name if self.album else str(self.id)
