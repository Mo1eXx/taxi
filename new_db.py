from models import *
from main import App

driver_list = [
    {
        'name': 'Иван Иванов',
        'driver_license': 'AB1234567',
        'car_mark': 'Toyota',
        'car_model': 'Corolla'
    },
    {
        'name': 'Василий Васильев',
        'driver_license': 'AB2345678',
        'car_mark': 'Lada',
        'car_model': 'Vesta'
    },
    {
        'name': 'Петр Петров',
        'driver_license': 'AB3456789',
        'car_mark': 'Nissan',
        'car_model': 'Skyline'
    },
]

order_list = [
    # Закрытые заказы
    {
        'driver_id': 1,
        'source': 'Индустриальная/Тольятти/,21',
        'destination': 'Индустриальная/Тольятти/,23',
    },
    {
        'driver_id': 1,
        'source': 'Молодёжная/Саратов/,10',
        'destination': 'Индустриальная/Тольятти/,21',
    },
    {
        'driver_id': 1,
        'source': 'Индустриальная/Тольятти/,10',
        'destination': 'Индустриальная/Тольятти/,20',
    },
    {
        'driver_id': 1,
        'source': 'Индустриальная/Тольятти/,15',
        'destination': 'Индустриальная/Тольятти/,16',
    },
    # Открытые заказы
    {
        'driver_id': 2,
        'source': 'Индустриальная/Тольятти/,21',
        'destination': 'Индустриальная/Тольятти/,23',
    },
    {
        'driver_id': 1,
        'source': 'Индустриальная/Тольятти/,23',
        'destination': 'Индустриальная/Тольятти/,26',
    },
    {
        'driver_id': 1,
        'source': 'Индустриальная/Тольятти/,2',
        'destination': 'Индустриальная/Тольятти/,23',
    },
]

app = App()

for driver in driver_list:
    app.create_obj(DriverBase, driver)

for order in order_list:
    app.create_obj(OrderBase, order)

print(app.get_list(DriverBase))
print(app.get_list(OrderBase))
