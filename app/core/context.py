from __future__ import annotations

from contextvars import ContextVar
from typing import Optional

from app.db.models import User


# 在 FastAPI 请求周期内存储当前用户，用于在响应中自动附带用户信息
current_user_ctx: ContextVar[Optional[User]] = ContextVar(
    "current_user_ctx", default=None
)


