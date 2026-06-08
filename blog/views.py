from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import PostForm
from django.shortcuts import render
from django.db.models import Q
from django.utils import timezone
from datetime import timedelta
from .utils import get_recommended_posts
from taggit.models import Tag

# HOME PAGE (Feed)
def home(request):
    posts = Post.objects.filter(status='published').order_by('-created_at')
    return render(request, 'blog/home.html', {'posts': posts})


# POST DETAIL
def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)

    post.views += 1
    post.save()

    return render(request, 'blog/detail.html', {'post': post})


# CREATE POST
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'blog/create_post.html', {'form': form})
def search(request):
    query = request.GET.get('q')

    posts = Post.objects.filter(
        Q(title__icontains=query) |
        Q(content__icontains=query) |
        Q(author__username__icontains=query)
    )

    return render(request, 'blog/search.html', {'posts': posts, 'query': query})

def trending_posts(request):
    last_7_days = timezone.now() - timedelta(days=7)

    posts = Post.objects.filter(
        status='published',
        created_at__gte=last_7_days
    ).order_by('-views')[:10]

    return render(request, 'blog/trending.html', {'posts': posts})

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)

    post.views += 1
    post.save()

    recommended = get_recommended_posts(post)

    return render(request, 'blog/detail.html', {
        'post': post,
        'recommended': recommended
    })
def trending_tags(request):
    tags = Tag.objects.all()[:10]
    return render(request, 'blog/tags.html', {'tags': tags})
def top_posts(request):
    posts = Post.objects.filter(status='published').order_by('-views')[:10]
    return render(request, 'blog/top.html', {'posts': posts})