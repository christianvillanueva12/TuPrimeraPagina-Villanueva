from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Author, Category, Post
from .forms import AuthorForm, CategoryForm, PostForm, PostSearchForm
from django.db.models import Q

def post_list(request):
    posts = Post.objects.all()
    return render(request, 'blog/post_list.html', {'posts': posts})

def author_create(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list') # Redirigir a la lista de entradas o una página de éxito
    else:
        form = AuthorForm()
    return render(request, 'blog/author_form.html', {'form': form, 'model_name': 'Autor'})

def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = CategoryForm()
    return render(request, 'blog/category_form.html', {'form': form, 'model_name': 'Categoría'})

def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form, 'model_name': 'Entrada'})

def post_search(request):
    form = PostSearchForm(request.GET)
    results = []
    if form.is_valid():
        query = form.cleaned_data['query']
        if query:
            results = Post.objects.filter(Q(title__icontains=query) | Q(content__icontains=query)).distinct()
    return render(request, 'blog/post_search.html', {'form': form, 'results': results})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})