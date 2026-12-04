from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.generics import ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.response import Response

from rest_framework_simplejwt.authentication import JWTAuthentication

from admission.models import Enrollment
from admission.serializers import EnrollmentSerializer
from admission.permissions import IsStudent

from subject.models import Course

class EnrollmentListView(ListAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsStudent]

    serializer_class = EnrollmentSerializer
    queryset = Enrollment.objects.all()

class EnrollmentCreateView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsStudent]

    def post(self,request,pk=None):

        form_data = request.data

        serializer_instance = EnrollmentSerializer(data=form_data)

        instance = get_object_or_404(Course,id=pk)

        self.check_object_permissions(request,instance)

        if serializer_instance.is_valid():

            serializer_instance.save(course=instance,student=request.user)

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class EnrollmentRetreiveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsStudent]

    serializer_class = EnrollmentSerializer
    queryset = Enrollment.objects.all()
