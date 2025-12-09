from django.contrib import admin
from django.urls import path, include

v1_api_patterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('user.urls')),
    path('hotels/', include('hotel.urls')),
]

urlpatterns = [
    # path('',  HealthCheckAPI.as_view()),
    # path('database-connection/',  DatabaseHealthCheckAPI.as_view()),
    path('api/', include([
        path('v1/', include(v1_api_patterns)),
        # path('v2/', include(v2_api_patterns)),
        # path('v3/', include(v3_api_patterns))
    ])),

]
