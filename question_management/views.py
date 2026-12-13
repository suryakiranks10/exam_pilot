from django.shortcuts import render,get_object_or_404

# Create your views here.
from rest_framework.generics import CreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import authentication,permissions

from question_management.serializers import QuestionSerializer
from assessment_management.models import Assesment

from question_management.models import Question

from accounts.permissions import IsTrainer


class QuestionCreateView(CreateAPIView):

    serializer_class = QuestionSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsTrainer]

    def perform_create(self, serializer):

        assessment_id = self.kwargs.get("pk")

        assessment_object = get_object_or_404(Assesment,id=assessment_id,trainer=self.request.user)

        return serializer.save(assessment=assessment_object)


class QuestionRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsTrainer]

    serializer_class = QuestionSerializer

    def get_queryset(self):

        return Question.objects.filter(assessment__trainer=self.request.user)