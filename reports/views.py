from django.shortcuts import render
from django.db.models import Count
from django.contrib.auth.decorators import login_required
from .models import Patient
from .utils import render_to_pdf
from django.http import HttpResponse

@login_required
def report_view(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')

    patients = Patient.objects.all()
    if start_date and end_date:
        patients = patients.filter(date_referred__range=[start_date, end_date])

    stats = patients.values('referred_by__name').annotate(total=Count('id'))

    labels = [item['referred_by__name'] for item in stats]
    data = [item['total'] for item in stats]

    return render(request, 'reports/report.html', {
        'stats': stats,
        'labels': labels,
        'data': data,
    })


@login_required
def export_pdf(request):
    patients = Patient.objects.all()
    stats = patients.values('referred_by__name').annotate(total=Count('id'))
    pdf = render_to_pdf('reports/pdf_template.html', {'stats': stats})
    return HttpResponse(pdf, content_type='application/pdf')
