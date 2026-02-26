from sqlalchemy import (
    ForeignKey, String, DateTime, Boolean
)
from sqlalchemy.orm import (
    DeclarativeBase, Mapped, mapped_column, relationship
)

from datetime import datetime


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class DriverBase(Base):
    __tablename__ = 'Drivers'

    name: Mapped[str] = mapped_column(String(128))
    driver_license: Mapped[str] = mapped_column(String(10))
    car_mark: Mapped[str] = mapped_column(String(64))
    car_model: Mapped[str] = mapped_column(String(64))

    orders: Mapped[list['OrderBase']] = relationship(
        back_populates='driver',
        cascade='all, delete-orphan'
    )

    def __repr__(self):
        return (
            f'Driver(id={self.id}, name={self.name}, '
            f'driver_license={self.driver_license}, '
            f'car_mark={self.car_mark}, '
            f'car_model={self.car_model})'
        )


class OrderBase(Base):
    __tablename__ = 'Orders'

    driver_id: Mapped[int] = mapped_column(ForeignKey('Drivers.id'))
    driver: Mapped['DriverBase'] = relationship(back_populates='orders')

    driver_name: Mapped[str] = mapped_column(String(64))
    driver_license: Mapped[str] = mapped_column(String(64))
    car_mark_model: Mapped[str] = mapped_column(String(64))
    source: Mapped[str] = mapped_column(String(64))
    destination: Mapped[str] = mapped_column(String(64))
    start_time_trip: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    status: Mapped[bool] = mapped_column(Boolean, default=False)

    def __repr__(self):
        return (
            f'Order(id={self.id}, driver_name={self.driver_name}, '
            f'driver_license={self.driver_license}, '
            f'car_mark_model={self.car_mark_model}, '
            f'source={self.source}, destination={self.destination}, '
            f'start_time_trip={self.start_time_trip}, '
            f'status={self.status})'
        )
