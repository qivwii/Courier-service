from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import os
from models import (
    Client,
    Courier,
    Route,
    PickupPoint,
    Tariff,
    Shipment,
    Paiment,
    CourierRoute,
    UserLogin, User
)

app = FastAPI(title="Courier Service API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True) 
#&  exist_ok значит что не будет выдаваться ошибка если папка уже существует

STATUSES = {
    1: "Заказ создан",
    2: "В обработке",
    3: "В пути",
    4: "Ожидает получения",
    5: "Доставлено"
}

TAGS = {
    "users": "Пользователи",
    "clients": "Клиенты",
    "couriers": "Курьеры",
    "routs": "Маршруты",
    "pickup_points": "Пункты выдачи",
    "tariffs": "Тарифы",
    "shipments": "Заказы",
    "payments": "Оплаты",
    "courier_routs": "Маршруты курьеров"
}

TABLES = {
    "users": (User, "users.json", "user_id"),
    "clients": (Client, "clients.json", "client_id"),
    "couriers": (Courier, "couriers.json", "courier_id"),
    "routs": (Route, "routs.json", "route_id"),
    "pickup_points": (PickupPoint, "pickup_points.json", "pickuppoint_id"),
    "tariffs": (Tariff, "tariffs.json", "tariff_id"),
    "shipments": (Shipment, "shipments.json", "shipment_id"),
    "payments": (Paiment, "payments.json", "paiment_id"),
    "courier_routs": (CourierRoute, "courier_routs.json", "courier_route_id")
}

#& ЧТЕНИЕ И ЗАПИСЬ В ФАЙЛ
def read_json(filename: str):
    path = os.path.join(DATA_DIR, filename)
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_json(filename: str, data):
    path = os.path.join(DATA_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

#& АВТОРИЗАЦИЯ
@app.post("/login", tags=['Авторизация'])
def login(data: UserLogin):
    users = read_json("users.json")
    for u in users:
        if u['login'] == data.login and u['password'] == data.password:
            return {
                "success": True,
                "user_id": u["user_id"],
                "fio": u["fio"],
                "login": u["login"],
                "role": u["role"] 
            }
        
    raise HTTPException(status_code=401, detail="Неверный логин или пароль")

#& ФУНКЦИЯ РЕГИСТРАЦИИ МАРШРУТОВ
def register_routes(entity):
    if entity not in TABLES:
        raise HTTPException(status_code=404, detail="Таблица не найдена")
    model, filename, id_field = TABLES[entity]

#& ПОЛУЧЕНИЕ ВСЕХ ЗАПИСЕЙ
    @app.get(f"/{entity}", tags=[TAGS[entity]])
    def get_all():
        return read_json(filename)

#& ПОЛУЧИТЬ ОДНУ ЗАПИСЬ ПО ID
    @app.get(f"/{entity}/{{idtem_id}}", tags=[TAGS[entity]])
    def get_one(item_id: int):
        data = read_json(filename)
        for item in data:
            if item[id_field] == item_id:
                return item
            
        raise Exception (status_code=404, detail="Запись не найдена")

#& ДОБАВИТЬ ЗАПИСЬ
    @app.post(f"/{entity}", tags=[TAGS[entity]])
    def create(item: dict):
        try:
            new_item = model(**item)
        except Exception as error:
            raise HTTPException(status_code=400, detail=str(error))
        data = read_json(filename)
        new_id = max([x[id_field] for x in data], default=0) + 1
        result = new_item.dict()
        result[id_field] = new_id
        data.append(result)
        save_json(filename, data)
        return result

#& ИЗМЕНИТЬ ЗАПИСЬ
    @app.put(f"/{entity}/{{idtem_id}}", tags=[TAGS[entity]])
    def update(item_id: int, item: dict):
        try:
            new_item = model(**item)
        except Exception as error:
            raise HTTPException(status_code=400, detail=str(error))
        data = read_json(filename)
        for i in range(len(data)):
            if data[i][id_field] == item_id:
                result = new_item.dict()
                result[id_field] = item_id
                data[i] = result
                save_json(filename, data)
                return result
            
        raise HTTPException(status_code=404, detail="Запись не найдена")

#& УДАЛИТЬ ЗАПИСЬ
    @app.delete(f"/{entity}/{{idtem_id}}", tags=[TAGS[entity]])
    def delete(item_id: int):
        data = read_json(filename)
        for item in data:
            if item[id_field] == item_id:
                data.remove(item)
                save_json(filename, data)
                return {"message": "Запись удалена"}

        raise HTTPException(status_code=404, detail="Запись не найдена")

for entity in TABLES:
    register_routes(entity)