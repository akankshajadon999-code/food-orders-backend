import logging
from django.db import DatabaseError
from django.http import JsonResponse
from django.views import View
from .services import MenuService

logger = logging.getLogger(__name__)


class MenuView(View):
    def get(self, request):
        try:
            service = MenuService()
            items = service.item_availability()
            return JsonResponse({"menu": items}, status=200)

        except DatabaseError:
            logger.exception("Database error while fetching menu")
            return JsonResponse(
                {"error": "Database error. Please try again later."},
                status=500,
            )

        except Exception:
            logger.exception("Unexpected error while fetching menu")
            return JsonResponse(
                {"error": "Internal server error."},
                status=500,
            )