from rest_framework.routers import (DefaultRouter)

from .views import (RecurringViewSet)

router = DefaultRouter()
router.register('',RecurringViewSet,basename='recurring')
urlpatterns = router.urls