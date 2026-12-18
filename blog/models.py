from django.conf import settings
from django.db import models
from django.utils import timezone

<<<<<<< HEAD

class Post(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
=======
<<<<<<< HEAD
=======

>>>>>>> upstream/main
class Post(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
>>>>>>> 457957e0c03b7a51067c702bf18ec1581aeec13f
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_date = models.DateTimeField(default=timezone.now)
    published_date = models.DateTimeField(blank=True, null=True)

    def publish(self):
        self.published_date = timezone.now()
        self.save()

<<<<<<< HEAD
    def _str_(self):
        return self.title
=======
    def __str__(self):
        return self.title
>>>>>>> 457957e0c03b7a51067c702bf18ec1581aeec13f
