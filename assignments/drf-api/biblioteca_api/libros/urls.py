from rest_framework.routers import DefaultRouter
from .views import AutorViewSet, LibroViewSet

router = DefaultRouter()

router.register(r'autor', AutorViewSet, basename='autor')
router.register(r'libro', LibroViewSet, basename='libro')

urlpatterns = router.urls