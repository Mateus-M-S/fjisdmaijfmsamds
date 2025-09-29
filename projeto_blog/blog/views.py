from django.shortcuts import render
from .models import Post
from .forms import CommentForm

# Create your views here.

def lista_posts(request):
    posts = Post.objects.all().order_by('-data_criacao')
    return render(request, 'blog/lista_posts.html', {'posts': posts})

def detalhe_post(request, pk):
    post = get object_or_404(Post, pk=pk)
    
    # filtrar os comentários 
    comments = post.comments.filter(ativo=True)
    
    #novo comentário
    novo_comentario = None
    
    if request.method == 'POST':
        comment_form = CommentForm(data=request.POST)
        if comment_form.is_valid():
            novo_comentatio = comment_form.save(commit=False)
            novo_comentario.post = post
            novo_comentario.save()
            novo_comentatio = CommentForm()
    else:
        comment_form = CommentForm()
        
    return render(request, 'blog/detalhe_post.html', {
        'post': post, 
        'comments': comments, 
        'novo_comentario': novo_comentario,
        'comment_form': comment_form
    })
    