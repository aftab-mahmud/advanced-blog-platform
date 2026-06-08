from django.shortcuts import get_object_or_404, redirect
from blog.models import Post
from .models import Reaction


def react_post(request, slug, type):
    post = get_object_or_404(Post, slug=slug)

    reaction, created = Reaction.objects.get_or_create(
        user=request.user,
        post=post,
        type=type
    )

    if not created:
        reaction.delete()

    return redirect('post_detail', slug=slug)