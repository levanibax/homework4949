from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from .serializers import EmailSerializer


class SendEmailView(APIView):
    def post(self, request):
        serializer = EmailSerializer(data=request.data)

        if serializer.is_valid():
            subject = serializer.validated_data['subject']
            message = serializer.validated_data['message']
            sender_email = serializer.validated_data['sender_email']

            # Always send to this email
            recipient_email = "giokhomaa@gmail.com"

            send_mail(
                subject,
                message,
                sender_email,
                [recipient_email],
                fail_silently=False,
            )

            return Response(
                {"detail": "Email sent successfully!"},
                status=status.HTTP_200_OK
            )

        return Response(
            {"error": "Invalid data"},
            status=status.HTTP_400_BAD_REQUEST
        )