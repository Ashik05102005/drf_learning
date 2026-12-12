from django.urls import path ,include
from rest_framework.routers import DefaultRouter
# from .views import StudentListCreateAPIView , StudentDetailAPIView
from .views import StudentViewSet

# router = DefaultRouter()
# router.register('students' , StudentViewSet)
router = DefaultRouter()
router.register('students' , StudentViewSet , basename='student')

urlpatterns = [
    # path('students/',StudentView.as_view() , name='students'),
    # path('students/',StudentListCreateAPIView.as_view() , name='student-list-create'),
    # path('students/<int:pk>/' , StudentDetailAPIView.as_view() , name='student-detail-view'),
    path('',include(router.urls))
    
]