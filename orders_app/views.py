import json
import logging
from django.db import DatabaseError
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from .services import MenuService, UserService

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




@method_decorator(csrf_exempt, name="dispatch")
class UserView(View):
    def get(self, request):
        try:
            service = UserService()
            users = service.list_users()
            return JsonResponse({"users": users}, status=200)

        except DatabaseError:
            logger.exception("Database error while fetching users")
            return JsonResponse(
                {"error": "Database error. Please try again later."},
                status=500,
            )

        except Exception:
            logger.exception("Unexpected error while fetching users")
            return JsonResponse(
                {"error": "Internal server error."},
                status=500,
            )

    def post(self, request):
        try:
            data = json.loads(request.body)
            service = UserService()
            user = service.create_user(data)
            return JsonResponse({"user": user}, status=201)

        except json.JSONDecodeError:
            return JsonResponse(
                {"error": "Invalid JSON body."},
                status=400,
            )

        except ValueError as e:
            return JsonResponse(
                {"error": str(e)},
                status=400,
            )

        except DatabaseError:
            logger.exception("Database error while creating user")
            return JsonResponse(
                {"error": "Database error. Please try again later."},
                status=500,
            )

        except Exception:
            logger.exception("Unexpected error while creating user")
            return JsonResponse(
                {"error": "Internal server error."},
                status=500,
            )


@method_decorator(csrf_exempt, name="dispatch")
class UserDetailView(View):
    def put(self, request, user_id):
        try:
            data = json.loads(request.body)
            service = UserService()
            user = service.update_user(user_id, data)
            return JsonResponse({"user": user}, status=200)

        except json.JSONDecodeError:
            return JsonResponse(
                {"error": "Invalid JSON body."},
                status=400,
            )

        except LookupError as e:
            return JsonResponse(
                {"error": str(e)},
                status=404,
            )

        except ValueError as e:
            return JsonResponse(
                {"error": str(e)},
                status=400,
            )

        except DatabaseError:
            logger.exception("Database error while updating user %s", user_id)
            return JsonResponse(
                {"error": "Database error. Please try again later."},
                status=500,
            )

        except Exception:
            logger.exception("Unexpected error while updating user %s", user_id)
            return JsonResponse(
                {"error": "Internal server error."},
                status=500,
            )

    def delete(self, request, user_id):
        try:
            service = UserService()
            service.delete_user(user_id)
            return JsonResponse(
                {"message": f"User {user_id} deleted successfully."},
                status=200,
            )

        except LookupError as e:
            return JsonResponse(
                {"error": str(e)},
                status=404,
            )

        except DatabaseError:
            logger.exception("Database error while deleting user %s", user_id)
            return JsonResponse(
                {"error": "Database error. Please try again later."},
                status=500,
            )

        except Exception:
            logger.exception("Unexpected error while deleting user %s", user_id)
            return JsonResponse(
                {"error": "Internal server error."},
                status=500,
            )