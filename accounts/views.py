from django.shortcuts import render

# Create your views here.
from rest_framework.generics import CreateAPIView
from accounts.serializers import TrainerSerializer
from accounts.permissions import IsOwner
from rest_framework.views import APIView
from rest_framework import authentication,permissions
from accounts.models import TrainerProfile
from accounts.serializers import TrainerProfileSerializer
from rest_framework.response import Response


from accounts.models import StudentProfile
from accounts.serializers import StudentProfileSerializer
from accounts.serializers import StudentSerializer

class TrainerSignupView(CreateAPIView):

    serializer_class = TrainerSerializer



class TrainerRetrieveUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self,request):

        auth_user = request.user

        qs = TrainerProfile.objects.get(user=auth_user)

        serializer_instance = TrainerProfileSerializer(qs)

        return Response(serializer_instance.data)

    def put(self,request):

        form_data = request.data

        instance = TrainerProfile.objects.get(user=request.user)

        serializer_instance = TrainerProfileSerializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

class StudentSignupView(CreateAPIView):

  serializer_class=StudentSerializer

class StudentRetrieveUpdateView(APIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]


  def get(self,request):

    auth_user_profile=StudentProfile.objects.get(user=request.user)

    serializer_instance=StudentProfileSerializer(auth_user_profile)

    return Response(serializer_instance.data)
  
  def put(self,request):

    form_data=request.data

    auth_user_profile=StudentProfile.objects.get(user=request.user)

    serializer_instance=StudentProfileSerializer(data=form_data,instance=auth_user_profile)

    if serializer_instance.is_valid():

      serializer_instance.save()
      
      return Response(serializer_instance.data)

    else:

      return Response(serializer_instance.errors)
