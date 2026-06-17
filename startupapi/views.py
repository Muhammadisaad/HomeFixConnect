from django.shortcuts import render
from .models import User,Vendor,Customer
from .serializers import UserSerializer
from rest_framework import viewsets
from rest_framework import permissions
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

# Create your views here.
class UserViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    permission_classes = [permissions.AllowAny]
    
class VendorViewSet(viewsets.ModelViewSet):
    queryset=User.objects.filter(is_vendor=True)
    serializer=UserSerializer
    permission_classes = [permissions.AllowAny]     
    
class MyTokenObtainPairView(TokenObtainPairView):
    
    serializer_class=TokenObtainPairSerializer
    
    
    # serializer.save(user=self.request.user)
# class VendorViewSet(viewsets.ModelViewSet):
#     queryset=Vendor.objects.all()
#     serializer_class=VendorSerializers
#     permission_classes = [permissions.AllowAny]
# class CustomerViewSet(viewsets.ModelViewSet):
#     queryset=Customer.objects.all()
#     serializer_class=CustomerSerializers
#     permission_classes = [permissions.AllowAny]
#     def perform_create(self, serializer):
        # This automatically sets the 'user' field to the person 
        # currently logged in, so you don't have to send it in the POST body.
        