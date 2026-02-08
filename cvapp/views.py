from django.shortcuts import render
from .models import PersonalInfo, ProfessionalObjective, Education, WorkExperience, Skill, Award, Reference
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.conf import settings
import os

def link_callback(uri, rel):
    """
    Convert HTML URIs to absolute system paths so xhtml2pdf can access images.
    """
    if uri.startswith(settings.MEDIA_URL):
        path = os.path.join(settings.MEDIA_ROOT, uri.replace(settings.MEDIA_URL, ""))
    elif uri.startswith(settings.STATIC_URL):
        path = os.path.join(settings.STATIC_ROOT, uri.replace(settings.STATIC_URL, ""))
    else:
        return uri  # absolute URL
    if not os.path.exists(path):
        raise Exception('Media URI not found: %s' % path)
    return path


def cv_home(request): 
    context = { 
        'personal': PersonalInfo.objects.first(), 
        'objective': ProfessionalObjective.objects.first(), 
        'education': Education.objects.all(), 
        'workexperience': WorkExperience.objects.all(), 
        'skills': Skill.objects.all(), 
        'awards': Award.objects.all(), 
        'references': Reference.objects.all(), 
    } 
    return render(request, 'cvapp/cv_home.html', context) 

 
# PDF view (optional) 
from django.http import HttpResponse 
from django.template.loader import get_template 
from xhtml2pdf import pisa 

 
def cv_pdf(request): 
    template_path = 'cvapp/cv_home.html' 
    context = { 
        'personal': PersonalInfo.objects.first(), 
        'objective': ProfessionalObjective.objects.first(), 
        'education': Education.objects.all(), 
        'workexperience': WorkExperience.objects.all(), 
        'skills': Skill.objects.all(), 
        'awards': Award.objects.all(), 
        'references': Reference.objects.all(), 
    } 
    response = HttpResponse(content_type='application/pdf') 
    response['Content-Disposition'] = 'filename="My_CV.pdf"' 
    template = get_template(template_path) 
    html = template.render(context) 
    # Use link_callback so images load in PDF
    pisa_status = pisa.CreatePDF(html, dest=response, link_callback=link_callback)
    if pisa_status.err: 
        return HttpResponse('We had some errors <pre>' + html + '</pre>') 
    return response
