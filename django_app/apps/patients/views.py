from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from .models import Patient, PatientProtocol
from .forms import PatientForm, PatientProtocolFormSet


@login_required
def patient_list_view(request):
    context = {
        "app": "patients",
        "model": "Patient",
        "search_fields": [{"id": "search__full_name", "placeholder": "Patient"}],
        "url_create": "patients:patient-create",
    }

    return render(request, "digital_clinic/list_view.html", context)


@login_required
def patient_detail_view(request, pk):

    obj = get_object_or_404(Patient, pk=pk)
    protocols = PatientProtocol.objects.filter(patient=obj)

    context = {
        "app": "patients",
        "obj": obj,
        "protocols": protocols,
        "buttons": {
            "back": "patients:patient-list",
            "edit": "patients:patient-update",
            "delete": "patients:patient-delete",
        },
    }

    return render(request, "patients/patient_detail.html", context)
    

@login_required
def patient_upsert_view(request, pk=None):
    if pk is None:
        patient = None
    else:
        patient = get_object_or_404(Patient, pk=pk)

    form = PatientForm(instance=patient)
    formset = PatientProtocolFormSet(instance=patient)

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        formset = PatientProtocolFormSet(request.POST, instance=patient)

        if form.is_valid():
            patient = form.save(commit=False)
            formset = PatientProtocolFormSet(request.POST, instance=patient)

            if formset.is_valid():
                form.save()
                formset.save()

                return redirect(reverse("patients:patient-detail", kwargs={"pk": patient.pk}))

    return render(
        request,
        "patients/patient_form.html",
        {
            "app": "patients",
            "form": form,
            "formset": formset,
        },
    )


@login_required
def patient_delete_view(request, pk):

    obj = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        obj.delete()
        return redirect("patients:patient-list")

    context = {
        "app": "patients",
        "title": "Patient",
        "obj": obj,
        "url_detail": "patients:patient-detail",
    }

    return render(request, "digital_clinic/delete_view.html", context)


# HTMX VIEWS


@login_required
def protocol_append(request):
    """Append an empty Protocol form"""
    form_data = request.POST
    context = {}
    max_prefix = -1

    # Find the prefix with the largest number.
    for k in form_data.keys():
        k_segments = k.split("-")

        # No dashes
        if len(k_segments) < 2:
            continue

        if k_segments[0] != "patientprotocol_set":
            continue

        try:
            max_prefix = max(max_prefix, int(k_segments[1]))
        except ValueError:
            continue

    context["prefix"] = f"patientprotocol_set-{max_prefix + 1}"
    context["total_forms"] = int(form_data["patientprotocol_set-TOTAL_FORMS"]) + 1

    return render(request, "patients/partials/protocol_append.html", context)


@login_required
def protocol_delete(request, prefix):
    form_data = request.POST
    context = {}

    # If this is a newly-created form, there is no need to prepend it -
    # just decrement the total number of forms.
    if f"{prefix}-id" not in form_data.keys():
        context["total_forms"] = int(form_data["patientprotocol_set-TOTAL_FORMS"]) - 1

    # Otherwise, make the form invisible since the formset still needs
    # to know that it has to be deleted.
    else:
        context["protocol_pk"] = form_data[f"{prefix}-id"]

    context["del"] = "on"
    context["prefix"] = prefix

    return render(request, "patients/partials/protocol_delete.html", context)

