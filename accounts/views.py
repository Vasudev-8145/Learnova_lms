from django.shortcuts import render
from rest_framework import status

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication
from rest_framework_simplejwt.authentication import JWTAuthentication

from accounts.models import User,TrainerProfile,StudentProfile
from accounts.serializers import TrainerSerializer,StudentSerializer,TrainerProfileSerializer,StudentProfileSerializer
from accounts.permissions import IsTrainerUser,IsStudentUser

class TrainerCreateView(APIView):

    def post(self,request):

        form_data = request.data

        serializer_instance = TrainerSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class StudentCreateView(APIView):

    def post(self,request):

        form_data = request.data

        serializer_instance = StudentSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class TrainerProfileUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsTrainerUser]

    def put(self,request):

        form_data = request.data

        trainer_profile_object = TrainerProfile.objects.get(trainer=request.user)

        serializer_instance = TrainerProfileSerializer(data=form_data,instance=trainer_profile_object)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class TrainerprofileGetView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsTrainerUser]

    def get(self,request):

        instance = request.user.trainer

        serializer_instance = TrainerProfileSerializer(instance)

        return Response(data=serializer_instance.data)
    
class StudentProfileUpdateView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsStudentUser]

    def put(self,request):

        form_data = request.data

        student_profile_object = StudentProfile.objects.get(student=request.user)

        serializer_instance = StudentProfileSerializer(data=form_data,instance=student_profile_object)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(data=serializer_instance.data)

        else:

            return Response(data=serializer_instance.errors)

class StudentProfileGetView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsStudentUser]

    def get(self,request):

        instance = request.user.student

        serializer_instance = StudentProfileSerializer(instance)

        return Response(data=serializer_instance.data)
    
