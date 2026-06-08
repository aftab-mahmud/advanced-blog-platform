from .models import Post


def get_recommended_posts(post):
    return Post.objects.filter(
        category=post.category,
        status='published'
    ).exclude(id=post.id)[:5]
