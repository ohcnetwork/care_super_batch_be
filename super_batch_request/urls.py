from rest_framework.routers import SimpleRouter

from super_batch_request.api.viewsets.batch_request import SuperBatchRequestView


class OptionalSlashRouter(SimpleRouter):
    def __init__(self):
        super().__init__()
        self.trailing_slash = "/?"


router = OptionalSlashRouter()
router.register(
    "",
    SuperBatchRequestView,
    basename="super_batch_request__root",
)

urlpatterns = router.urls
