

class CreateUpdateDelete:
    Session = None
    engine = None
    DriverBase = None
    OrderBase = None

    def get_object(self, session, obj_id, obj_class):
        """Получаем запись по id"""
        return (
            session.query(obj_class)
            .filter(obj_class.id == obj_id)
            .one_or_none()
        )

    def status(self, obj_id, obj_class):
        with self.Session(self.engine) as session:
            obj = self.get_object(session, obj_id, obj_class)
            if obj.status == True:
                obj.status = False
            else:
                obj.status = True
            session.commit()

    def get_list(self, obj_class):
        with self.Session(self.engine) as session:
            return (
                session.query(obj_class)
                .all()
            )

    def create_obj(self, obj_class, data):
        """Создание записи"""
        with self.Session(self.engine) as session:
            if obj_class == self.DriverBase:
                driver = obj_class(**data)
                session.add(driver)
                session.commit()
            else:
                driver = self.get_object(
                    session, data['driver_id'], self.DriverBase
                )
                order = obj_class(
                    **data
                )
                order.status = True
                order.driver_id = driver.id
                order.driver_name = driver.name
                order.driver_license = driver.driver_license
                order.car_mark_model = f'{driver.car_mark} {driver.car_model}'

                session.add(order)
                session.commit()

    def update_obj(self, obj_class, obj_id, data):
        """Обновление данных в базе"""
        with self.Session(self.engine) as session:
            obj = self.get_object(session, obj_id, obj_class)
            if obj_class == self.OrderBase:
                if obj.status == False:
                    print('нельзя изменить!')
            else:

                for attr, val in data.items():
                    if hasattr(obj_class, attr) and (val != ''):
                        setattr(obj, attr, val)
                session.commit()

    def delete_obj(self, obj_id, obj_class):
        """Удаление записи"""
        with self.Session(self.engine) as session:
            obj = self.get_object(session, obj_id, obj_class)
            if obj is not None:
                session.delete(obj)
                session.commit()
            return obj
