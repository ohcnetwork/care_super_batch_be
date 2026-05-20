from rest_framework.routers import SimpleRouter

from super_batch_request.api.viewsets.batch_request import SuperBatchRequestView

router = SimpleRouter()
router.register(
    "",
    SuperBatchRequestView,
    basename="super_batch_request",
)

urlpatterns = router.urls
