from django import forms

from ..patients.models import Patient, PatientProtocol
from .models import ECGReport
from ..core.forms.fields import AutocompleteField


class ECGReportForm(forms.ModelForm):
    patient = AutocompleteField(Patient, "full_name", "patient")

    class Meta:
        model = ECGReport
        fields = "__all__"
        widgets = {
            "ecg_date": forms.DateInput(attrs={"type": "date"}),
            "ecg_time": forms.TimeInput(attrs={"type": "time"}),
            "date": forms.DateInput(attrs={"type": "date"}),
        }