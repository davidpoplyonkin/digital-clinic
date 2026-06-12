from django.urls import path
from . import views

app_name = "patients"

urlpatterns = [
    path("", views.patient_list_view, name="patient-list"),
    path("<int:pk>/", views.patient_detail_view, name="patient-detail"),
    path("new/", views.patient_upsert_view, name="patient-create"),
    path("<int:pk>/update/", views.patient_upsert_view, name="patient-update"),
    path("<int:pk>/delete/", views.patient_delete_view, name="patient-delete"),

    # HTMX
    path("htmx/protocol/new/", views.protocol_append, name="protocol-append"),
    path(
        "htmx/protocol/<str:prefix>/delete/",
        views.protocol_delete,
        name="protocol-delete",
    ),
]
