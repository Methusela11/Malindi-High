from rest_framework.routers import DefaultRouter
from .views import ClassStreamViewSet

router = DefaultRouter()

router.register(
    r'class-streams',
    ClassStreamViewSet
)

urlpatterns = router.urls