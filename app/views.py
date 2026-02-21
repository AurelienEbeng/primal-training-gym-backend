from django.shortcuts import render
from rest_framework.views import APIView
from . models import *
from rest_framework.response import Response
from . serializer import *
from rest_framework import status
from django.shortcuts import get_object_or_404
from .services import *
# Create your views here.


class ReactView(APIView):

    serializer_class = ReactSerializer

    def get(self, request):
        output = [{"name":output.name,"classType": output.classType, "time": output.time, 
                   "date": output.date, "id": output.id}
                  for output in Reservations.objects.all()]
        return Response(output)

    def post(self, request):
        mutable_data = update_mutable_data_with_correct_time_format(request.data.copy())
        serializer = ReactSerializer(data=mutable_data)
        if serializer.is_valid(raise_exception=True):
            is_the_class_in_the_past,error_message = is_class_in_the_past(serializer.validated_data.get('date'),
                                                                   serializer.validated_data.get('classType'))
            if is_the_class_in_the_past:
                return Response(data=error_message,status=status.HTTP_400_BAD_REQUEST)
            
            is_form_data_valid, error_message = validate_form_data(serializer.validated_data.get('date'),
                                                                   serializer.validated_data.get('time'),
                                                                   serializer.validated_data.get('classType'))
            if is_form_data_valid == False:
                return Response(data=error_message,status=status.HTTP_400_BAD_REQUEST)
            
            serializer.save()
            return Response(serializer.data)
        
    def delete(self, request, pk, format=None):
        """
        Handles the DELETE request for a single object instance.
        """
        snippet = get_object_or_404(Reservations, pk=pk)
        snippet.delete() # Deletes the object from the database
        # Return a 204 No Content response upon successful deletion
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    def put(self, request, pk):
        """
        Handles PUT requests: update an existing snippet identified by pk.
        """
        snippet = get_object_or_404(Reservations, pk=pk)
        mutable_data = update_mutable_data_with_correct_time_format(request.data.copy())
        serializer = ReactSerializer(snippet, data=mutable_data)
        if serializer.is_valid():
            is_form_data_valid, error_message = validate_form_data(serializer.validated_data.get('date'),
                                                                   serializer.validated_data.get('time'),
                                                                   serializer.validated_data.get('classType'))
            if is_form_data_valid == False:
                return Response(data=error_message,status=status.HTTP_400_BAD_REQUEST)
            
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)