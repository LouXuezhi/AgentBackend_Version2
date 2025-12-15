"""统一响应格式工具"""
import time
from typing import Any, Generic, TypeVar, Optional

from pydantic import BaseModel

from app.core.context import current_user_ctx

T = TypeVar("T")


class UserInfo(BaseModel):
    """响应中附带的当前用户简要信息"""

    id: str
    username: str | None = None
    email: str | None = None
    full_name: str | None = None


class StandardResponse(BaseModel, Generic[T]):
    """标准响应格式"""
    code: int = 0
    message: str = "success"
    data: T
    timestamp: int | None = None
    # 当前认证用户信息；未登录或无需认证的接口为 None
    user: Optional[UserInfo] = None

    def __init__(self, data: T, code: int = 0, message: str = "success", **kwargs):
        # 自动补充时间戳
        if "timestamp" not in kwargs:
            kwargs["timestamp"] = int(time.time())

        # 如果调用方没有显式传 user，则尝试从上下文中获取当前用户
        if "user" not in kwargs:
            try:
                user = current_user_ctx.get()
            except Exception:
                user = None

            if user is not None:
                kwargs["user"] = UserInfo(
                    id=str(user.id),
                    username=user.username,
                    email=user.email,
                    full_name=user.full_name,
                )

        super().__init__(code=code, message=message, data=data, **kwargs)


class ErrorResponse(BaseModel):
    """错误响应格式"""
    code: int
    message: str
    detail: str | None = None

