
from .views import UserViewSet, MyTokenObtainPairView,VendorViewSet
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
router=DefaultRouter()
router.register(r'users',UserViewSet,basename='user')
router.register(r'vendors',VendorViewSet,basename='vendor')
# router.register(r'customers',CustomerViewSet,basename='customer')
urlpatterns = [
    path('',include(router.urls)),
    # path('register/',views.register,name='register'),
    path('login/',MyTokenObtainPairView.as_view(),name="token_obtain_pair"),
    
    path('docs/',SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('schema/',SpectacularAPIView.as_view(), name='schema'),
]
