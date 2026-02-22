from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Incident, Area


def home(request):
    """Homepage with active incidents"""
    incidents = Incident.objects.filter(is_active=True).order_by('-created_at')
    areas = Area.objects.all()
    
    return render(request, 'traffic/home.html', {
        'incidents': incidents,
        'areas': areas,
    })


def incident_detail(request, incident_id):
    """Show single incident details"""
    incident = get_object_or_404(Incident, id=incident_id)
    return render(request, 'traffic/incident_detail.html', {
        'incident': incident,
    })


@login_required
def report_incident(request):
    """Form for users to report incidents"""
    if request.method == 'POST':
        # Get data from form
        title = request.POST.get('title')
        description = request.POST.get('description')
        incident_type = request.POST.get('incident_type')
        severity = request.POST.get('severity')
        area_id = request.POST.get('area')
        location_description = request.POST.get('location_description')
        
        # Create incident
        area = Area.objects.get(id=area_id)
        Incident.objects.create(
            title=title,
            description=description,
            incident_type=incident_type,
            severity=severity,
            area=area,
            location_description=location_description,
            reported_by=request.user,
            is_active=True
        )
        
        return redirect('home')
    
    areas = Area.objects.all()
    return render(request, 'traffic/report.html', {
        'areas': areas,
        'types': Incident.INCIDENT_TYPES,
        'severities': Incident.SEVERITY_LEVELS,
    })