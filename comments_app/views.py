from django.shortcuts import render, get_object_or_404, redirect
from blog.models import Post
from .models import Comment
from .forms import CommentForm


def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()

    return redirect('post_detail', slug=slug)


def reply_comment(request, comment_id):
    parent = get_object_or_404(Comment, id=comment_id)
    post = parent.post

    if request.method == "POST":
        content = request.POST.get('content')

        Comment.objects.create(
            post=post,
            user=request.user,
            parent=parent,
            content=content
        )

    return redirect('post_detail', slug=post.slug)