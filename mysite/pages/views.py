from django.shortcuts import render, get_object_or_404
from .models import Project

# Create your views here.
# pages/views.py



def home_page_view(request):
    return render(request, 'home.html')

def projects_page_view(request):
    projects = Project.objects.all()
    context = {'projects': projects
               }
    return render(request, 'projects.html', context)
    
def cv_page_view(request):
    return render(request, 'cv.html')

def project_detail_view(request, pk):
    project = get_object_or_404(Project, pk=pk)
    context = {
        'project': project, 
    }
    return render(request, 'project_detail.html', context) 