import os
from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from store.sitemaps import StaticViewSitemap, CategorySitemap, ProductSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'categories': CategorySitemap,
    'products': ProductSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('', include('store.urls')),
    path('users/', include('users.urls')),
    re_path(r'^wp-content/uploads/(?P<path>.*)$', serve, {'document_root': os.path.join(settings.BASE_DIR, 'data', 'uploads', 'uploads')}),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    # On some shared hosting, you might need to serve media files manually if not using a cloud provider
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
