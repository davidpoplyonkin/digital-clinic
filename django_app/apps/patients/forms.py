from django import forms
from .models import Patient, PatientProtocol
from ..core.forms.fields import AutocompleteField


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = "__all__"
        widgets = {
            "dob": forms.DateInput(attrs={"type": "date"}),
            "last_disp": forms.DateInput(attrs={"type": "date"}),
            "last_colonoscopy": forms.DateInput(attrs={"type": "date"}),
        }

class PatientProtocolForm(forms.ModelForm):
    class Meta:
        model = PatientProtocol
        fields = "__all__"

PatientProtocolFormSet = forms.inlineformset_factory(
    Patient,
    PatientProtocol,
    form=PatientProtocolForm,
    extra=0,
    can_delete=True,
)