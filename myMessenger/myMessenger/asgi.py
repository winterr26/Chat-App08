"""
ASGI config for myMessenger project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myMessenger.settings')

django_asgi_app = get_asgi_application()

# imports
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from ChatApp import routing

application = ProtocolTypeRouter({
"http": django_asgi_app,

"websocket": AuthMiddlewareStack(
URLRouter(
routing.websocket_urlpatterns
)
),
})