from django.shortcuts import render , redirect
from django.http import HttpResponse
from django.urls import reverse
from .models import Post, AboutUs
from django.http import Http404
from django.core.paginator import Paginator
from .forms import ContactForm
import logging

# Create your views here.
# posts = [
#         { 'id': 1 ,'title':'post 1', 'content':'content of post 1'}, 
#         { 'id': 2 ,'title':'post 2', 'content':'content of post 2'},
#         { 'id': 3 ,'title':'post 3', 'content':'content of post 3'},
#         { 'id': 4 ,'title':'post 4', 'content':'content of post 4'},
#     ]

def index(request):
    blog_title = "BLOG POSTS"
    # getting datas (like img,title,content) from post models.py
    all_posts = Post.objects.all()
    # paginator
    # how many post want in first page
    paginator = Paginator(all_posts, 4)
    # current page number 
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    return render(request,'index.html',{'blog_title':blog_title, 'page_obj':page_obj})

def detail(request ,slug):
    # post = next((item for item in posts if item['id'] == post_id),None)
    # logger = logging.getLogger("Testing")
    # logger.debug(f'post variable is {post}')
    try:
         post = Post.objects.get(slug=slug)
         related_posts = Post.objects.filter(category=post.category).exclude(pk=post.pk)
    except Post.DoesNotExist:
        raise Http404("Post does not exist")     
    return render(request,'detail.html',{'post':post ,'related_posts':related_posts})

def old_url(request):
    return redirect(reverse("blog:new_page_url"))

def new_url(request):
    return HttpResponse("Redirect topic: you are at new url (redirect fun is in django.shortcut),(reverse() is used to get the URL path of a view by its name instead of hardcoding it .This helps when you change URLs in urls.py later — you don’t have to update them everywhere in your code. )")

def contact_view(request):
       if request.method == 'POST':
          name = request.POST.get('name')
          email = request.POST.get('email')
          message = request.POST.get('message')
          form =  ContactForm(request.POST)
          logger = logging.getLogger("Testing")
          if form.is_valid():
             logger.debug(f'post variable is {form.cleaned_data['name']}, {form.cleaned_data['email']}, {form.cleaned_data['message']}')
             success_message = "Your form submitted successfully..."
             return render(request,'contact.html',{'form':form, 'success_message':success_message})
          else:
              logger.debug('Form validation failure.')
              return render(request,'contact.html',{'form':form, 'name':name, 'email':email, 'message':message})
       return render(request,'contact.html')

def about_view(request):
    about_content = AboutUs.objects.first()
    if about_content is None or not about_content.content:
        about_content = "DEFAULT CONTENT GOES HERE........"
    else:
        about_content = about_content.content
    return render(request,'about.html', {'about_content': about_content})
