from django.utils.translation import gettext_lazy

try:
    from pretix.base.plugins import PluginConfig
except ImportError:
    raise RuntimeError("Please use pretix 2.7 or above to run this plugin!")

__version__ = "1.0.0"


class PluginApp(PluginConfig):
    name = "pretix_nets_easy"
    verbose_name = "nets Easy Payments"

    class PretixPluginMeta:
        name = gettext_lazy("nets Easy Payments")
        author = "Martin Gross"
        description = gettext_lazy(
            "Accept payments through the nets (formerly DIBS) Easy payment gateway"
        )
        picture = "pretix_nets_easy/logo.svg"
        visible = True
        version = __version__
        category = "PAYMENT"
        compatibility = "pretix>=2.7.0"

    def ready(self):
        from . import signals  # NOQA


default_app_config = "pretix_nets_easy.PluginApp"
