from blog_app.models import article , categury

def recent_articles(request):
    recent_articles=article.objects.all().order_by('-updated_time' , '-published_date')[:3]
    category = categury.objects.all()
    return {'recent_articles' : recent_articles , 'categories' : category}