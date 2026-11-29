
from django.urls import path

from accounts.views import TrainerCreateView,StudentCreateView
from accounts.views import TrainerProfileUpdateView,TrainerprofileGetView
from accounts.views import StudentProfileUpdateView,StudentProfileGetView

from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [

    # route for trainer creation
    path("trainer/",TrainerCreateView.as_view()),

    # route for student creation
    path("student/",StudentCreateView.as_view()),

    # route for token creation
    path("token/",ObtainAuthToken.as_view()),

    # route for trainer profile updation
    path("trainer/profile/complete/",TrainerProfileUpdateView.as_view()),

    # route for trainer profile detailing
    path("trainer/profile/me/",TrainerprofileGetView.as_view()),

    # route for jwt access token creation
    path("jwt/token/",TokenObtainPairView.as_view()),

    # route for jwt refresh token creation
    path("jwt/token/refresh/",TokenRefreshView.as_view()),

    # route to student profile update view
    path("student/profile/complete/",StudentProfileUpdateView.as_view()),

    # route to student profile get
    path("student/profile/me/",StudentProfileGetView.as_view()),
]