
from django.db import models

class Design(models.Model):
    title = models.CharField(max_length=100)
    designer_name = models.CharField(max_length=100)
    image_url = models.URLField()
    likes = models.IntegerField(default=0)

    def __str__(self):
        return self.title


