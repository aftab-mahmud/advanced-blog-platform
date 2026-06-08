from django.db import models
from django.contrib.auth.models import User
from blog.models import Post


class Reaction(models.Model):
    REACTION_TYPES = (
        ('like', 'Like'),
        ('love', 'Love'),
        ('clap', 'Clap'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='reactions')

    type = models.CharField(max_length=10, choices=REACTION_TYPES)

    class Meta:
        unique_together = ('user', 'post', 'type')