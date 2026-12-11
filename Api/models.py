from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

#& ПОЛЬЗОВАТЕЛЬ АВТОРИЗАЦИЯ
class UserLogin(BaseModel):
    login: str
    password: str

class User(BaseModel):
    user_id: int
    fio: str = Field(..., mini_length = 1, max_length = 200)
    login: str
    password: str
    role: Literal["админ", "курьер", "клиент"]

#& КЛИЕНТ
class Client(BaseModel):
    client_id: int
    last_name: str = Field(..., mini_length = 1, max_length = 100)
    first_name: str = Field(..., mini_length = 1, max_length = 100)
    middle_name: str | None = None
    phone: str = Field(..., min_length = 11, max_length = 12)
    email: str = Field(..., min_length = 5, max_length = 100)
    adress: str = Field(..., min_length = 2, max_length = 100)

#& КУРЬЕР
class Courier(BaseModel):
    courier_id: int
    last_name: str = Field(..., mini_length = 1, max_length = 100)
    first_name: str = Field(..., mini_length = 1, max_length = 100)
    middle_name: str | None = None
    phone: str = Field(..., min_length = 11, max_length = 12)
    employment_status: str

#& МАРШРУТ
class Route(BaseModel):
    route_id: int
    route_name: str = Field(..., min_length = 2, max_length = 100)
    start_point: str = Field(..., min_length = 2, max_length = 100)
    end_point: str = Field(..., min_length = 2, max_length = 100)
    distance_km: float = Field(..., ge = 0)
    planned_time: str

#& ПУНКТ ВЫДАЧИ
class PickupPoint(BaseModel):
    pickuppoint_id: int
    name: str = Field(..., min_length = 2, max_length = 100)
    addres: str = Field(..., min_length = 2, max_length = 100)
    working_hours: str = Field(..., min_length = 4, max_length = 4)

#& ТАРИФ
class Tariff(BaseModel):
    tariff_id: int
    tariff_name: str = Field(..., min_length = 1, max_length = 100)
    prace_per_kg: float = Field(..., ge = 0)
    base_price: float = Field(..., ge = 0)
    delivery_days: float = Field(..., ge = 0)

#& ОТПРАВКА
class Shipment(BaseModel):
    shipment_id: int
    client_id: int
    courier_id: int
    route_id: int
    pickuppoint_id: int
    tariff_id: int
    status_id: int
    creation_date: date
    sender_address: str = Field(..., min_length = 2, max_length = 100)
    recipient_adress: str = Field(..., min_length = 2, max_length = 100)
    weight_kg: float = Field(..., gt = 0)
    delivery_cost: float = Field(..., ge = 0)

#& ОПЛАТА
class Paiment(BaseModel):
    paiment_id: int
    shipment_id: int
    payment_date: date
    amount: float = Field(..., ge = 0)
    payment_method: Literal["карта", "наличные", "частичная оплата"]
    payment_status: str

#& СВЯЗЬ КУРЬЕР МАРШРУТ
class CourierRoute(BaseModel):
    courier_route_id: int
    courier_id: int
    route_id: int    