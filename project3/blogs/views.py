from django.shortcuts import render

# Create your views here.
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EditPostForm, NewPostForm
from .models import BlogPost


def home(request):
    posts = BlogPost.objects.all()
    return render(request, "blogs/home.html", {"posts": posts})


def post_detail(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def new_post(request):
    if request.method != "POST":
        form = NewPostForm()
    else:
        form = NewPostForm(data=request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            return redirect("blogs:post_detail", post_id=post.id)
    return render(request, "blogs/new_post.html", {"form": form})


@login_required
def edit_post(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    if post.owner != request.user:
        raise Http404("You do not have permission to edit this post.")

    if request.method != "POST":
        form = EditPostForm(instance=post)
    else:
        form = EditPostForm(instance=post, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect("blogs:post_detail", post_id=post.id)
    return render(request, "blogs/edit_post.html", {"post": post, "form": form})
