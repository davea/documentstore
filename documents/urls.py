from django.urls import path

from .views import (
    DocumentListView,
    DocumentListViewAJAX,
    DocumentImportedOK,
    DocumentTagsEdit,
    DocumentImageRotate,
)

app_name = "documents"
urlpatterns = [
    path("", DocumentListView.as_view(), name="document_list"),
    path("ajax", DocumentListViewAJAX.as_view(), name="document_list_ajax"),
    path(
        "<int:pk>/imported_ok",
        DocumentImportedOK.as_view(),
        name="document_imported_ok",
    ),
    path(
        "<int:pk>/tags_edit",
        DocumentTagsEdit.as_view(),
        name="document_tags_edit",
    ),
    path(
        "<int:pk>/rotate/<int:angle>",
        DocumentImageRotate.as_view(),
        name="document_image_rotate",
    ),
]
