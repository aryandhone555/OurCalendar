from django.urls import path
from .views import (
    CalendarLoginView,
    CalendarLogoutView,
    calendar_view,
    get_month_photos,
    get_photos,
    upload_photo,
)

from .views import (
    CalendarLoginView,
    CalendarLogoutView,
    calendar_view,
    upload_photo,
)


urlpatterns = [
    path("", calendar_view, name="calendar"),

    path(
        "login/",
        CalendarLoginView.as_view(),
        name="login",
    ),

    path(
        "logout/",
        CalendarLogoutView.as_view(),
        name="logout",
    ),

    path(
        "upload/",
        upload_photo,
        name="upload_photo",
    ),

    path(
        "api/photos/",
        get_photos,
        name="get_photos",
    ),

    path(
        "api/month-photos/",
        get_month_photos,
        name="get_month_photos",
    ),
]