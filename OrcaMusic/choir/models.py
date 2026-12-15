from django.db import models

# Create your models here.

class Album(models.Model):
    album_name = models.CharField(max_length=100)
    artiste_name = models.CharField(max_length=50)
    released_at = models.DateTimeField(auto_now=False, auto_now_add=False)
    description = models.TextField()
    album_cover = models.ImageField(upload_to="cover", default="cover/IVE_Empathy.png")
    
    def __str__(self):
        return self.album_name
    