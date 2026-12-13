from django.urls import path

from . import views

# The first argument is the URL, `name=` is what you use in {% url 'name' %}
# and in NAV (config.py).
urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("tracking/", views.tracking, name="tracking"),
    path("resources/", views.resources_hrt, name="resources_hrt") # the template is description.html yes ik i should've changed the name
]
