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
        mutable_data = request.data.copy()
        time_from_request = request.data.get('time')
        converted_time = convert_str_to_time(time_from_request)
        mutable_data['time'] = converted_time
        serializer = ReactSerializer(data=mutable_data)
        if serializer.is_valid(raise_exception=True):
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
        serializer = ReactSerializer(snippet, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)