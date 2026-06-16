from django.shortcuts import render, get_object_or_404
from .models import Post

def lista_post(request):
    posts_blog = Post.objects.all()
    
    return render(request, "index.html", {"posts": posts_blog})

def post_detalhe(request, id):
    posts_unico = get_object_or_404(Post, id=id)

    return render(request, "post_detalhe.html", {"post": posts_unico})