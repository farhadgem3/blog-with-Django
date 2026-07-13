from django.db import models
from django.conf import settings
from django.urls import reverse
from django.utils.text import slugify   
from django.contrib.auth.models import User

class categury(models.Model):
    title = models.CharField(max_length=100)
    create = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# Create your models here.
class article(models.Model):
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE , related_name="articles")
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="blog/article")
    content = models.TextField()
    slug = models.SlugField(blank=True,unique=True, auto_created=True)
    category = models.ManyToManyField(categury , related_name="articles")
    published_date = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

    # class Meta:
    #     ordering = ('-published_date' , '-updated_time')

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("blog_app:detaile_page", kwargs={"slug": self.slug})
    
    def save(self, force_insert = False, force_update = False, using = None, update_fields = None):
        self.slug = slugify(self.title)
        super(article , self).save()
    
    def total_likes(self):
        """تعداد کل لایک‌های مقاله"""
        return self.likes.count()
    
    def is_liked_by(self, user):
        """آیا کاربر خاصی این مقاله را لایک کرده؟"""
        if user.is_authenticated:
            return self.likes.filter(user=user).exists()
        return False

class Coment(models.Model):
    post = models.ForeignKey(article , on_delete=models.CASCADE , related_name='coments')
    authur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE , related_name="coments")
    parent = models.ForeignKey('self' , on_delete=models.CASCADE , related_name="replies" , null=True , blank=True)
    context = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.context
        
    

class massage(models.Model):
    title = models.CharField(max_length=100)
    massage = models.TextField()
    email = models.EmailField()
    create_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title


class like(models.Model):
    post = models.ForeignKey(article , on_delete=models.CASCADE , related_name="likes")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE , related_name="likes")
    create_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # هر کاربر فقط یک بار می‌تواند مقاله را لایک کند
        unique_together = ['user', 'post']


    def __str__(self):
        return f"{self.user} like {self.post}"  