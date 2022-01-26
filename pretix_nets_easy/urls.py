from django.conf.urls import include, url

from .views import NotifyView, PayView

event_patterns = [
    url(
        r"^nets_easy/",
        include(
            [
                url(
                    r"^(?P<order>[^/]+)/(?P<hash>[^/]+)/(?P<payment>[0-9]+)/$",
                    PayView.as_view(),
                    name="pay",
                ),
                url(
                    r"^notify/(?P<order>[^/]+)/(?P<hash>[^/]+)/(?P<payment>[^/]+)/$",
                    NotifyView.as_view(),
                    name="notify",
                ),
            ]
        ),
    ),
]
