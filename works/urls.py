
from django.urls import path

from works.views import TaskCreateView
from works.views import TaskRetrieveUpdateDeleteView

urlpatterns = [

    # route for creating tasks
    path("module/<int:pk>/task/",TaskCreateView.as_view()),

    # route to task retreive,update,delete view
    path("task/<int:pk>/",TaskRetrieveUpdateDeleteView.as_view()),
]