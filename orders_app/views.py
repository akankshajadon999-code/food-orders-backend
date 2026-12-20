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



class MenuItemDetailView(View):
    def get(self, request, item_id):
        try:
            service = MenuService()
            item = service.item_details(item_id)
            return JsonResponse({"item": item}, status=200)

        except LookupError as e:
            return JsonResponse({"error": str(e)}, status=404)

        except DatabaseError:
            logger.exception("Database error while fetching menu item %s", item_id)
            return JsonResponse(
                {"error": "Database error. Please try again later."},
                status=500,
            )

        except Exception:
            logger.exception("Unexpected error while fetching menu item %s", item_id)
            return JsonResponse(
                {"error": "Internal server error."},
                status=500,
            )