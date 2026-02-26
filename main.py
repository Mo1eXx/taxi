import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from models import Base, DriverBase, OrderBase
from utils import CreateUpdateDelete


class App(CreateUpdateDelete):
    engine = create_engine('sqlite:///sql.db')
    Session = Session
    DriverBase = DriverBase
    OrderBase = OrderBase
    base = DriverBase

    def __init__(self):
        Base.metadata.create_all(self.engine)
        super().__init__()

    def input_text(self):
        txt = input('-> ')
        return txt

    def start_text(self):
        print('---TAXI---')
        print('/list - для переключения между списками')
        print('/help - показать подсказки\n')
        self.base = OrderBase
        self.get_new_list(self.base)

    def get_new_list(self, base):
        if base == DriverBase:
            self.base = OrderBase
        else:
            self.base = DriverBase
        for driver in self.get_list(self.base):
            print(driver)
        self.managment()

    def help_text(self):
        print('/exit - для выхода')
        print('/list - перекдючение между списками')
        print('/create - добавить новую запись в текущий список')
        print('/update - изменить запись текущего списка')
        print('/delete - удалить запись текущего списка')
        print('/status - для смены статуса на противоположный')
        print('\n/help - меню подсказок')
        self.managment()

    def create(self, base):
        data = self.set_data(base)
        if base == DriverBase:
            new_base = OrderBase
        else:
            new_base = DriverBase
        print(base, new_base)
        self.create_obj(base, data)
        self.get_new_list(new_base)

    def new_status(self, base):
        if base == DriverBase:
            print('нет доступных статусов')
        else:
            obj_id = input('id записи: ')
            if obj_id:
                self.status(obj_id, base)
                for data in self.get_list(base):
                    print(data)
            else:
                print('Запись не найдена')

    def delete(self, obj_class):
        obj_id = input('id записи: ')

        if obj_id:
            self.delete_obj(obj_id, obj_class)
            self.managment()
        else:
            print('Запись уже удалена')
            self.managment()

    def set_data(self, base):
        data = {}
        if base == DriverBase:
            not_list = ['id']
        else:
            not_list = [
                'driver_name', 'driver_license',
                'car_mark_model', 'start_time_trip', 'id',
                'status'
            ]
        for column in self.base.__table__.columns:
            if column.name not in not_list:
                data[column.name] = input(column.name+': ')
        return data

    def update(self, obj_class):
        obj_id = int(input('Введите id записи: '))
        if obj_id:
            data = self.set_data(obj_class)
            self.update_obj(obj_class, obj_id, data)
            print(data)
        else:
            print('Такой записи нет')
            self.managment()

    def managment(self):
        hand = self.input_text()
        match hand:
            case '/list':
                self.get_new_list(self.base)
            case '/help':
                self.help_text()
            case '/create':
                self.create(self.base)
            case '/update':
                self.update(self.base)
            case '/delete':
                self.delete(self.base)
            case '/exit':
                print('Завершение работы')
                sys.exit(0)
            case '/status':
                self.new_status(self.base)
            case _:
                print('Команда не распознона')
                self.help_text()


def main():
    app = App()
    app.start_text()
    app.managment()


if __name__ == '__main__':
    main()
