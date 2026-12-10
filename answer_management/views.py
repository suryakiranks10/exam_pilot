from rest_framework.generics import CreateAPIView,UpdateAPIView,ListAPIView
from rest_framework import authentication, permissions
from rest_framework.exceptions import PermissionDenied, ValidationError

from django.shortcuts import get_object_or_404

from answer_management.models import Answer
from answer_management.serializers import AnswerSerializer,AnswerEvaluationSerializer

from submissions_management.models import Submission
from question_management.models import Question

from answer_management.services import evaluate_answer
from rest_framework.response import Response


class AnswerCreateView(CreateAPIView):

    serializer_class = AnswerSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        return Answer.objects.filter(
            submission__student=self.request.user
        )

    def perform_create(self, serializer):

        if self.request.user.role != 'student':
            raise PermissionDenied("Only students can submit answers.")

        submission_id = self.kwargs.get('submission_id')

        question_id = self.kwargs.get('question_id')

        submission_obj = get_object_or_404(
            Submission,
            id=submission_id,
            student=self.request.user
        )

        if submission_obj.status != 'started':
            raise ValidationError("Submission is not open.")

        question_obj = get_object_or_404(
            Question,
            id=question_id,
            assessment_id=submission_obj.assessment_id
        )

        serializer.save(
            submission=submission_obj,
            question=question_obj
        )


class AnswerListView(ListAPIView):

    serializer_class = AnswerSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        if self.request.user.role != 'trainer':
            raise PermissionDenied("Only trainers can view answers.")

        submission_id = self.kwargs.get('submission_id')

        return Answer.objects.filter(
            submission__id=submission_id,
            submission__assessment__trainer=self.request.user,
            submission__status='completed'
        ).order_by('question__order')



class AnswerEvaluationView(UpdateAPIView):

    serializer_class = AnswerEvaluationSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):

        if self.request.user.role != 'trainer':
            raise PermissionDenied("Only trainers can evaluate answers.")

        return Answer.objects.filter(
            submission__assessment__trainer=self.request.user,
            submission__status='completed'
        )

    def update(self, request, *args, **kwargs):

        answer_obj = self.get_object()

        result = evaluate_answer(
            answer_obj.question,
            answer_obj.answer
        )

        answer_obj.mark = result['mark']
        answer_obj.remark = result['remark']

        answer_obj.save()

        serializer = self.get_serializer(answer_obj)

        return Response(serializer.data)

