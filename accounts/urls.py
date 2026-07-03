from .views import AccountCrud
from rest_framework.routers import DefaultRouter
from django.urls import path, include


router = DefaultRouter()
router.register('accounts', AccountCrud, basename='accounts')

urlpatterns = router.urls