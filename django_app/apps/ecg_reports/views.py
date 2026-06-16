from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse, Http404

from .models import ECGReport
from ..patients.models import PatientProtocol
from .forms import ECGReportForm

try:
    from .utils.ecgr_pdf_generator import generate_pdf
except ModuleNotFoundError:
    from ..core.utils.example_pdf_generator import generate_pdf


@login_required
def ecgr_list_view(request):
    context = {
        "app": "ecg_reports",
        "model": "ECGReport",
        "search_fields": [
            {
                "id": "search__patient__full_name",
                "placeholder": "Patient",
            }
        ],
        "url_create": "ecg_reports:ecgr-create",
    }

    return render(request, "digital_clinic/list_view.html", context)

@login_required
def ecgr_detail_view(request, pk):
    mcr = get_object_or_404(ECGReport, pk=pk)

    context = {
        "app": "ecg_reports",
        "obj": mcr,
        "buttons": {
            "back": "ecg_reports:ecgr-list",
            "edit": "ecg_reports:ecgr-update",
            "cp": "ecg_reports:ecgr-copy",
            "print": "ecg_reports:ecgr-print",
            "delete": "ecg_reports:ecgr-delete",
        },
    }

    return render(request, "ecg_reports/ecgr_detail.html", context)

class ECGReportCreateView(LoginRequiredMixin, CreateView):
    model = ECGReport
    form_class = ECGReportForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["app"] = "ecg_reports"

        return context


class ECGReportUpdateView(LoginRequiredMixin, UpdateView):
    model = ECGReport
    form_class = ECGReportForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["app"] = "ecg_reports"

        return context
    

@login_required
def ecgr_delete_view(request, pk):

    obj = get_object_or_404(ECGReport, pk=pk)

    if request.method == "POST":
        obj.delete()
        return redirect("ecg_reports:ecgr-list")

    context = {
        "app": "ecg_reports",
        "title": "ECG Report",
        "obj": obj,
        "url_detail": "ecg_reports:ecgr-detail",
    }

    return render(request, "digital_clinic/delete_view.html", context)

@login_required
def ecgr_copy(request, pk):
    obj = get_object_or_404(ECGReport, pk=pk)

    fields = {
        field.name: getattr(obj, field.name)
        for field in obj._meta.fields
        if field != "id"
    }

    form = ECGReportForm(fields)

    context = {"app": "ecg_reports", "form": form}

    return render(request, "ecg_reports/ecgreport_form.html", context)

@login_required
def ecgr_print(request, pk):
    try:
        obj = ECGReport.objects.prefetch_related("patient", "protocol").get(pk=pk)
    except ECGReport.DoesNotExist:
        raise Http404("ECG Report object not found")

    response = HttpResponse(generate_pdf(obj), content_type="application/pdf")
    response["Content-Disposition"] = "attachment; filename=ecgr.pdf"

    return response
    
# HTMX Views
@login_required
def patient_protocol_search(request):
    patient = request.POST.get("patient")
    protocols = PatientProtocol.objects.filter(patient__full_name=patient)
    context = {
        "options": protocols,
        "selected": request.POST.get("protocol")
    }

    return render(request, "ecg_reports/partials/patient_protocols_options.html", context)