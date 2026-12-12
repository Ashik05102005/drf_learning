from .models import Student
from .serializers import StudentSerializer
from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status


class StudentViewSet(ViewSet):
    def list(self , request):
        students = Student.objects.all()
        serializer = StudentSerializer(students , many = True)
        return Response(serializer.data)

    def create(self,request):
        serializer = StudentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED )
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self , request , pk = None ):
        try :
            student = Student.objects.get(pk = pk)
        except Student.DoesNotExist:
            return Response({'error' : 'Student not found'} , status=status.HTTP_404_NOT_FOUND)
        serializer = StudentSerializer(student)
        return Response(serializer.data)

    def update(self,request , pk = None):
        try :
            student = Student.objects.get(pk = pk)
        except Student.DoesNotExist:
            return Response({'error' : 'Student not found'} , status=status.HTTP_404_NOT_FOUND)
        serilaizer = StudentSerializer(student , data = request.data)
        if serilaizer.is_valid():
            serilaizer.save()
            return Response(serilaizer.data)
        return Response(serilaizer.errors , status = status.HTTP_400_BAD_REQUEST)

    def partial_update(self , request , pk = None):
        try :
            student = Student.objects.get(pk = pk)
        except Student.DoesNotExist:
            return Response({'error' : 'Student not found'} , status=status.HTTP_404_NOT_FOUND)
        serializer = StudentSerializer(student , data = request.data , partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

    def destroy(self , request , pk = None):
        try :
            student = Student.objects.get(pk = pk)
        except Student.DoesNotExist:
            return Response({'error' : 'Student not found'} , status=status.HTTP_404_NOT_FOUND)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    



# from rest_framework.generics import GenericAPIView
# from rest_framework.mixins import (ListModelMixin , CreateModelMixin,
#                                    UpdateModelMixin , DestroyModelMixin , RetrieveModelMixin)4

# class StudentListCreateAPIView(ListModelMixin , CreateModelMixin , GenericAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer

#     def get(self,request):
#         return self.list(request)
    
#     def post(self,request):
#         return self.create(request)

# class StudentDetailAPIView(GenericAPIView , UpdateModelMixin , RetrieveModelMixin , DestroyModelMixin):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer

#     def get(self , request , pk):
#         return self.retrieve(request , pk = pk)

#     def put(self ,request , pk):
#         return self.update(request , pk = pk)

#     def patch(self , request , pk):
#         return self.partial_update(request , pk = pk)

#     def delete(self , request , pk ):
#         return self.destroy(request , pk = pk)

    














# from django.shortcuts import render
# from rest_framework.viewsets import ModelViewSet
# from rest_framework.views import APIView
# from .models import Student
# from .serializers import StudentSerializer
# from rest_framework.response import Response
# from rest_framework import status

# Create your views here.
# class StudentViewSet(ModelViewSet):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer

# class StudentView(APIView):
#     def get(self , request):
#         students = Student.objects.all()

#         serializer = StudentSerializer(students , many = True)

#         return Response(serializer.data)

#     def post(self , request):
#         serializer = StudentSerializer(data = request.data)
#         if serializer.is_valid() :
#             serializer.save()

#             return Response(
#                 serializer.data , 
#                 status=status.HTTP_201_CREATED
#             )
#         return Response(
#             serializer.errors ,
#             status=status.HTTP_400_BAD_REQUEST
#         )


# class StudentDetailView(APIView):

#     # GET - Retrieve one student 
#     def get(self,request , pk):
#         try:
#             student = Student.objects.filter(id = pk)
#         except Student.DoesNotExist:
#             return Response({'error':'Student not found'} , status=status.HTTP_404_NOT_FOUND)
#         serializer = StudentSerializer(student)
#         return Response(serializer.data , status=status.HTTP_200_OK)

#     # PUT - Update entire student data 
#     def put(self , request , pk):
#         try:
#             student = Student.objects.filter(id = pk)
#         except Student.DoesNotExist:
#             return Response({'error':'Student not found'} , status=status.HTTP_404_NOT_FOUND)
        
#         serializer = StudentSerializer(student , data = request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors , status= status.HTTP_400_BAD_REQUEST)

#     # PATCH - Update Selected fields 
#     def patch(self , request ,pk):
#         try:
#             student = Student.objects.filter(id = pk)
#         except Student.DoesNotExist:
#             return Response({'error':'Student not found'} , status=status.HTTP_404_NOT_FOUND)

#         serializer = StudentSerializer(student , data = request.data , partial = True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors , status = status.HTTP_400_BAD_REQUEST)

#     # Delete - Delete a student 
#     def delete(self , request , pk):
#         try:
#             student = Student.objects.filter(id = pk)
#         except Student.DoesNotExist:
#             return Response({'error':'Student not found'} , status=status.HTTP_404_NOT_FOUND)
#         student.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
        
