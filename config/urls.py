from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from core_app import views


urlpatterns = i18n_patterns(
    path('admin/', admin.site.urls),
    path('', include('core_app.urls')),
    path('accounts/', include('accounts_app.urls')),
    path('pets/', include('pets_app.urls')),
    path('chat/', include('chat_app.urls')),
    path('rosetta/', include('rosetta.urls')),
    path('i18n/', include('django.conf.urls.i18n')),
    prefix_default_language=False
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
