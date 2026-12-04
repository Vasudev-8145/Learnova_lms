

from django.urls import path

from admission.views import EnrollmentListView,EnrollmentCreateView
from admission.views import EnrollmentRetreiveUpdateDeleteView

urlpatterns = [

    # route to enrollment list
    path("enrollment/all/",EnrollmentListView.as_view()),

    # route to enrollment create view
    path("course/<int:pk>/enrollment/",EnrollmentCreateView.as_view()),

    # route to enrollment retreive,update,delete view
    path("enrollment/<int:pk>/",EnrollmentRetreiveUpdateDeleteView.as_view()),
]