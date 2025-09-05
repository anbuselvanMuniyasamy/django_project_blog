from django.shortcuts import render

def custom_page_404_error(request, exception):
    return render(request ,'404.html' ,status = 404)