from django.urls import path
from .views import ProductModelViewSet

urlpatterns = [
    path("products/", ProductModelViewSet.as_view({'get': 'list'})),
    path("products/create/", ProductModelViewSet.as_view({'post': 'create'})),
    path("products/<int:pk>/", ProductModelViewSet.as_view({'get': 'retrieve'})),
    path(
        "products/update/<int:pk>/", 
        ProductModelViewSet.as_view({
            "put": "update",
            "patch": "partial_update",
        }),
    ),
    path("products/delete/<int:pk>/", ProductModelViewSet.as_view({'delete': 'destroy'})),
]

