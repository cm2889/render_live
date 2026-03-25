from django.urls import path,include
from . import views 

#from rest_framework.routers import DefaultRouter

# router = DefaultRouter()
# router.register('teacher', views.TeacherListCreateView, basename='teacher')
# router.register('student', views.StudentListCreateView, basename='student')

urlpatterns = [
    #path('', include(router.urls)),
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/',   views.LoginView.as_view(),name='login'),
    path('profile/', views.ProfileView.as_view(), name='profile'),

    path('teacher/', views.TeacherListCreateView.as_view(), name='teacher-list'),
    path('teacher/<int:pk>/', views.TeacherRetrieveUpdateDestroyAPIView.as_view(), name='teacher-detail'),

    path('student/', views.StudentListCreateView.as_view(), name='student-list'),
    path('student/<int:pk>/', views.StudentRetrieveUpdateDestroyAPIView.as_view(), name='student-detail'),

    path('course/', views.CourseListCreateView.as_view(), name='course-list'),
    path('course/<int:pk>/', views.CourseRetrieveUpdateDestroyAPIView.as_view(), name='course-detail'),

    path('enrollment/', views.EnrollmentListCreateView.as_view(), name='enrollment-list'),
    path('enrollment/<int:pk>/', views.EnrollmentRetrieveUpdateDestroyAPIView.as_view(), name='enrollment-detail'),

    path('lesson/', views.LessonListCreateView.as_view(), name='lesson-list'),
    path('lesson/<int:pk>/', views.LessonRetrieveUpdateDestroyAPIView.as_view(), name='lesson-detail'),

    path('assignment/', views.AssignmentListCreateView.as_view(), name='assignment-list'),
    path('assignment/<int:pk>/', views.AssignmentRetrieveUpdateDestroyAPIView.as_view(), name='assignment-detail'),

    path('submission/', views.SubmissionListCreateView.as_view(), name='submission-list'),
    path('submission/<int:pk>/', views.SubmissionRetrieveUpdateDestroyAPIView.as_view(), name='submission-detail'),

    path('result/', views.ResultListCreateView.as_view(), name='result-list'),
    path('result/<int:pk>/', views.ResultRetrieveUpdateDestroyAPIView.as_view(), name='result-detail'),


    
]
