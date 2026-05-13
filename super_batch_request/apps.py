from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

PLUGIN_NAME = "super_batch_request"


class SuperBatchRequestConfig(AppConfig):
    name = PLUGIN_NAME
    verbose_name = _("Care Super Batch")
