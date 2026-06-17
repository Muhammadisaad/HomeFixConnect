
from .models import User,Customer,Vendor
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class UserSerializer(serializers.ModelSerializer):
    profile=serializers.SerializerMethodField(method_name='get_profile')
    password=serializers.CharField(write_only=True)
    confirm_password=serializers.CharField(write_only=True)
    extra_details = serializers.JSONField(write_only=True, required=False)
   
   
    class Meta :
        model=User
        fields=['username','email','is_customer','is_vendor','profile','password','confirm_password','extra_details']
        
    def validate(self,data):
            if data['password'] != data['confirm_password']:
                raise serializers.ValidationError('fields donot mathc')
            
            return data

    def get_profile(self,obj):
             if obj.is_customer:
                  c = getattr(obj, 'customer_profile', None),
                  if c:
                     
                    return {
                     'address':obj.customer_profile.address,
                      
                      
                     
                 }
             if obj.is_vendor:
                 v = getattr(obj, 'vendor_profile', None)
                 if v:
                  return{
                     'team_size':obj.vendor_profile.team_size,
                      'working_time':obj.vendor_profile.working_time,
                      'working_days':obj.vendor_profile.working_days,
                      'status':obj.vendor_profile.status
                 }
             return None

    def create(self,validated_data):
        validated_data.pop('confirm_password') 
        extra_data = validated_data.pop('extra_details', {})
        user=User.objects.create_user(**validated_data)
        # extra_data = validated_data.pop('extra_details', {})
        if user:
            if user.is_customer:
                  Customer.objects.create(user=user, **extra_data)
            elif user.is_vendor:
                  Vendor.objects.create(user=user, **extra_data)
            return user





class MyTokenObtainSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls,user):
        
        token=super().get_token(user)
        
        
        token['username']=user.username
        token['is_vendor']=user.is_vendor
        token['is_customer']=user.is_customer
        
        return token
    
    def validate(self,attrs):
        
        data=super().validate(attrs)
        
        data['username']=self.user.username
        data['is_vendor']=self.user.is_vendor
        data['is_customer']=self.user.is_customer
        return data