from django.urls import path

from . import views

app_name = "ecg_reports"

urlpatterns = [
    path("", views.ecgr_list_view, name="ecgr-list"),
    path("<int:pk>/", views.ecgr_detail_view, name="ecgr-detail"),
    path("new/", views.ECGReportCreateView.as_view(), name="ecgr-create"),
    path("<int:pk>/update/", views.ECGReportUpdateView.as_view(), name="ecgr-update"),
    path("<int:pk>/delete/", views.ecgr_delete_view, name="ecgr-delete"),
    path("<int:pk>/print/", views.ecgr_print, name="ecgr-print"),
    path("<int:pk>/copy/", views.ecgr_copy, name="ecgr-copy"),

    #HTMX
    path(
        "htmx/patient/protocols",
        views.patient_protocol_search,
        name="patient-protocols-search",
    ),
]