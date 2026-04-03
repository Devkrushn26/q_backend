
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Q-Learning Header"
admin.site.site_title = "Q-learning Title"
admin.site.index_title = "Dashboard"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("user/", include("user.urls")),
    path("", include("courses.urls")),
    path("cart/", include("cart.urls")),
    path("payment/", include("payment.urls")),
    path("contactUs/", include("contactUs.urls")),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
