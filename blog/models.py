from django.db import models
from django.contrib.auth.models import User
from taggit.managers import TaggableManager


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Post(models.Model):

    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    )

    VISIBILITY_CHOICES = (
        ('public', 'Public'),
        ('private', 'Private'),
        ('followers', 'Followers Only'),
    )

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)

    author = models.ForeignKey(User, on_delete=models.CASCADE)

    thumbnail = models.ImageField(upload_to='thumbnails/', null=True, blank=True)

    content = models.TextField()

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)

    tags = TaggableManager()

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')

    visibility = models.CharField(max_length=20, choices=VISIBILITY_CHOICES, default='public')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    views = models.PositiveIntegerField(default=0)
    meta_description = models.CharField(max_length=160, blank=True)
    meta_keywords = models.CharField(max_length=255, blank=True)
    
    def __str__(self):
        return self.title