from django.db import models

# Create your models here.
class GalleryImage(models.Model):
    title = models.CharField(max_length=50)
    image_url = models.URLField(max_length=500)
    category = models.CharField(max_length=50)
    address = models.CharField(max_length=200)
    uploaded_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title
    
