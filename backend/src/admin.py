import secrets

from fastapi import FastAPI
from sqladmin import Admin, ModelView
from sqladmin.authentication import AuthenticationBackend
from sqladmin.filters import StaticValuesFilter
from starlette.requests import Request as StarletteRequest

from core import settings, engine
from model import Request, RequestStatus


class AdminAuth(AuthenticationBackend):
    async def login(self, request: StarletteRequest) -> bool:
        form = await request.form()
        username = str(form.get("username", ""))
        password = str(form.get("password", ""))

        if secrets.compare_digest(username, settings.ADMIN_USER) and secrets.compare_digest(
            password, settings.ADMIN_PASSWORD
        ):
            request.session.update({"token": "ok"})
            return True
        return False

    async def logout(self, request: StarletteRequest) -> bool:
        request.session.clear()
        return True

    async def authenticate(self, request: StarletteRequest) -> bool:
        return request.session.get("token") == "ok"


class RequestAdmin(ModelView, model=Request):
    name = "Заявка"
    name_plural = "Заявки"

    column_list = [
        Request.id,
        Request.name,
        Request.phone,
        Request.status,
        Request.created_at,
    ]
    column_searchable_list = [Request.name, Request.phone]
    column_sortable_list = [Request.id, Request.created_at]
    column_filters = [
        StaticValuesFilter(
            Request.status,
            values=[(s.name, s.value) for s in RequestStatus],
            title="Статус",
        ),
    ]
    column_default_sort = [(Request.created_at, True)]

    can_create = False


def setup_admin(app: FastAPI) -> None:
    auth = AdminAuth(secret_key=settings.SECRET_KEY)
    admin = Admin(app, engine, authentication_backend=auth)
    admin.add_view(RequestAdmin)