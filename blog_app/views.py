from django.http import JsonResponse
from django.shortcuts import render , redirect , get_object_or_404
from account.models import user , profile
from django.urls import reverse 
from django.core.paginator import Paginator
from django.views.generic import ListView , DetailView , TemplateView
from .models import article , categury , Coment , massage , like
from .forms import ContactUs
from django.contrib.auth.decorators import login_required

# Create your views here.

# def blog_home(request):
#     articles = article.objects.all().order_by('-published_date')
#     # return redirect(reverse('blog_app:detaile_page', args=[1]))
#     # art = article.objects.get(id=1)
#     # print(art.get_absolute_url())
#     # recent_art = article.objects.all().order_by('-published_date' , '-updated_time')[:3]
#     return render(request, 'index.html' , {'articles': articles , 'profiles': profile})

class BlogHomeView(ListView):
    model = article
    template_name = 'index.html'
    context_object_name = 'articles'
    ordering = ['-published_date']

    def get_context_data(self, **kwargs):
        # برای ارسال داده‌های اضافی مثل profiles به قالب
        context = super().get_context_data(**kwargs)
        context['profiles'] = profile.objects.all() # یا هر فیلتری که مدنظر دارید
        return context

class PostDetailView(DetailView):
    model = article
    template_name = 'post-details.html'
    context_object_name = 'article'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        context_text = request.POST.get('context')
        parent_id = request.POST.get('parent_id')
        
        if context_text and request.user.is_authenticated:
            comment_data = {
                'context': context_text,
                'post': self.object,
                'authur': request.user
            }
            
            # اگر parent_id وجود داشت و معتبر بود
            if parent_id and parent_id.isdigit():
                try:
                    parent_comment = Coment.objects.get(id=parent_id, post=self.object)
                    comment_data['parent'] = parent_comment
                except Coment.DoesNotExist:
                    pass  # اگر parent نامعتبر بود، کامنت معمولی ایجاد می‌شود
            
            Coment.objects.create(**comment_data)
        
        return redirect('blog_app:detaile_page', slug=self.object.slug)
    
    def get_context_data(self, **kwargs):
        user = self.request.user
        context= super().get_context_data(**kwargs)
        if user.is_authenticated:
            if self.request.user.likes.filter(post__slug=self.object.slug, user__id = self.request.user.id).exists():
                context['liked'] = True
            else:
                context['liked'] = False
        return context 


def Posts(request):
    articles = article.objects.all().order_by('-published_date')
    page_number = request.GET.get('page')
    paginator = Paginator(articles, 2)
    articless = paginator.get_page(page_number)

    return render(request, 'blog.html' , {'articles': articless})

def category(request , pk=None):
    categorys = categury.objects.get(id=pk)
    articles = categorys.articles.all()
    return render(request, 'blog.html' , {'articles': articles})

def search(request):
    q = request.GET.get('q')
    articles = article.objects.filter(title__icontains=q)
    page_number = request.GET.get('page')
    paginator = Paginator(articles, 2)
    articless = paginator.get_page(page_number)
    return render(request, 'blog.html' , {'articles': articless})

def contactus(request):
    if request.method == 'POST':
        form = ContactUs(data=request.POST)
        if form.is_valid():
            form.save(commit=True)
    else:
        form = ContactUs()
    return render(request, 'contact.html', {'form': form})

def Like(request, slug, pk):
    """
    ویو AJAX برای لایک - فقط JSON برمی‌گرداند
    """

    try:
        # بررسی آیا کاربر قبلاً لایک کرده
        like_record = like.objects.get(post__slug=slug, user_id=request.user.id)
        # آنلایک کردن
        like_record.delete()
        return JsonResponse({"responce" : "unliked"})

    except like.DoesNotExist:
        # لایک کردن
        like.objects.create(post_id=pk, user_id=request.user.id)
        return JsonResponse({"responce" : "liked"})
    
class AboutView(TemplateView):
    template_name = "about.html"

