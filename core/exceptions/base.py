from dataclasses import dataclass

from fastapi import status


@dataclass
class ServerException(Exception):
    """
    Базовый класс эксепшенов.
    Для создания своего собственного отнаследоваться от него
    и переопределить.

    :param code: HTTP статус код, возвращаемый в респонсе
    :param error_code: код самой ошибки. Нужен для более
    гибкого логирования и сбора метрик в будущем.
    """

    code: int = status.HTTP_400_BAD_REQUEST
    error_code: int = status.HTTP_400_BAD_REQUEST

    @property
    def message(self):
        return "Произошла непредвиденная ошибка во время работы приложения"


@dataclass
class NotFoundException(ServerException):
    code: int = status.HTTP_404_NOT_FOUND
    error_code: int = status.HTTP_404_NOT_FOUND


@dataclass
class ForbiddenException(ServerException):
    code: int = status.HTTP_403_FORBIDDEN
    error_code: int = status.HTTP_403_FORBIDDEN


@dataclass
class UnauthorizedException(ServerException):
    code: int = status.HTTP_401_UNAUTHORIZED
    error_code: int = status.HTTP_401_UNAUTHORIZED


@dataclass
class InstanceAlreadyExistException(ServerException):
    code: int = status.HTTP_409_CONFLICT
    error_code: int = status.HTTP_409_CONFLICT


@dataclass
class FieldValidationException(ServerException):
    code: int = status.HTTP_422_UNPROCESSABLE_ENTITY
    error_code: int = status.HTTP_422_UNPROCESSABLE_ENTITY
