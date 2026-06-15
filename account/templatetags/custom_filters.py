from django import template
import datetime

register = template.Library()

@register.filter(name='my_filter')
def my_filter(value, arg):
    return value[:arg]

@register.simple_tag
def current_time(format_string):
    return datetime.datetime.now().strftime(format_string)

@register.inclusion_tag('includes/result.html')
def recent_post(queryset):
    return {'recent_posts': queryset}
    