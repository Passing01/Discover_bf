from django.shortcuts import render

def home(request):
    return render(request, 'home.html')
from django.views.generic import TemplateView
from django.urls import path
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.http import HttpResponse
@method_decorator(login_required, name='dispatch')
class HomeView(TemplateView):
    template_name = 'home.html'

    def get(self, request, *args, **kwargs):
        return HttpResponse("Welcome to Discover BF!")
urlpatterns = [
    path('', HomeView.as_view(), name='home'),
]
from django.urls import include, path
urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('accounts/', include('accounts.urls')),
    path('bookings/', include('bookings.urls')),
    path('accommodations/', include('accommodations.urls')),
    path('events/', include('events.urls')),
]
from django.conf import settings
from django.conf.urls.static import static
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='home'),
    path('accounts/', include('accounts.urls')),
    path('bookings/', include('bookings.urls')),
    path('accommodations/', include('accommodations.urls')),
    path('events/', include('events.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)