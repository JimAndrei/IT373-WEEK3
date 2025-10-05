from django.shortcuts import render, get_object_or_404
from .models import Announcement
# Create your views here.

def announcement_list(request):
    lists = Announcement.objects.all().order_by('created_at')
    return render(request, 'list.html', {'lists': lists})

def announcement_detail(request, id):
    detail = get_object_or_404(Announcement, id=id)
    return render(request, 'detail.html', {'detail': detail})
