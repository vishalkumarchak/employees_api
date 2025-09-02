from rest_framework import routers
from api_classbased_app.viewsets import *



router = routers.DefaultRouter()
router.register('',StudentViewSet)
