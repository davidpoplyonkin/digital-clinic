from django.db import models
from django.urls import reverse

from ..patients.models import Patient, PatientProtocol


class ECGReport(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    protocol = models.ForeignKey(PatientProtocol, blank=True, null=True, on_delete=models.CASCADE)
    visit = models.CharField(max_length=32, blank=True)
    ecg_date = models.DateField(verbose_name="ECG date")
    ecg_time = models.TimeField(verbose_name="ECG time")

    ecg_by = models.CharField(max_length=64, verbose_name = "ECG by")
    ecg_quality = models.CharField(
        choices=[
            ("good", "Good"),
            ("satisfactory", "Satisfactory"),
            ("unsatisfactory", "Unsatisfactory")
        ],
        verbose_name="ECG quality"
    )
    lead_analyzed = models.CharField(max_length=32)

    heart_rate = models.PositiveIntegerField(verbose_name="Heart rate")
    rr_interval = models.PositiveIntegerField(verbose_name="RR interval")
    pr_interval = models.PositiveIntegerField(verbose_name="PR interval")
    qrs_interval = models.PositiveIntegerField(verbose_name="QRS interval")
    af_qrs = models.IntegerField(verbose_name="aF QRS")
    qt_interval = models.PositiveIntegerField(verbose_name="QT interval")
    qtc_f_interval = models.PositiveIntegerField(verbose_name="QTc Fredericia’s interval")
    qtc_interval = models.PositiveIntegerField(verbose_name="QTc interval")

    ecg_assessment = models.CharField(
        choices=[
            ("normal", "Normal"),
            ("abnormal", "Abnormal"),
        ],
        verbose_name="ECG assessment"
    )

    rhythm = models.TextField()
    axis = models.TextField()
    conduction = models.TextField()
    morphology = models.TextField()
    conclusion = models.TextField()

    date = models.DateField()
    assessment_by = models.CharField(max_length=64, verbose_name="Assessment by")

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"ECG Report #{self.pk}"

    def get_absolute_url(self):
        return reverse("ecg_reports:ecgr-detail", kwargs={"pk": self.pk})
