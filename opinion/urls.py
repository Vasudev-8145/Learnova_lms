
from django.urls import path

from opinion.views import ReviewListView
from opinion.views import ReviewCreateView
from opinion.views import ReviewRetrieveUpdateDeleteView

urlpatterns = [

    # route to review listing
    path("review/all/",ReviewListView.as_view()),

    # route to creating review
    path("course/<int:pk>/review/",ReviewCreateView.as_view()),

    # route to retrieve,update,delete review
    path("review/<int:pk>/",ReviewRetrieveUpdateDeleteView.as_view()),
]