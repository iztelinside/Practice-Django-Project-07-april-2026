from django.http import HttpResponse

def index(request):
    return HttpResponse('<h2>Hello Main Page</h2>')

def about(request):
    return HttpResponse('<h2>Hello About Page</h2>')
