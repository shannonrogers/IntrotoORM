from sqlalchemy import create_engine, String, DateTime, Integer, ForeignKey, Text
from sqlalchemy.orm import sessionmaker,declarative_base, Mapped, mapped_column, relationship
from datetime import datetime

engine = create_engine('sqlite:///pet_clinic.db')

Base = declarative_base()

Session = sessionmaker(bind=engine)
session = Session()


class Owners(Base): 
    __tablename__ = 'owners'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    pets: Mapped[list['Pets']] = relationship('Pets', back_populates='owner')

class Pets(Base): 
    __tablename__ = 'pets'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    species: Mapped[str] = mapped_column(String(50), nullable=False)
    breed: Mapped[str] = mapped_column(String(50))
    age: Mapped[int] = mapped_column(Integer)
    owner_id: Mapped[int] = mapped_column(Integer, ForeignKey('owners.id'), nullable=False, )


    owner: Mapped['Owners'] = relationship('Owners', back_populates='pets') 
    appointments: Mapped[list['Appointments']] = relationship('Appointments', back_populates='pet')
    

class Vets(Base): 
    __tablename__ = 'vets'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    specialization: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    appointments: Mapped[list['Appointments']] = relationship('Appointments', back_populates='vet')

class Appointments(Base): 
    __tablename__ = 'appointments'

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(Integer, ForeignKey('pets.id'), nullable=False)
    vet_id: Mapped[int] = mapped_column(Integer, ForeignKey('vets.id'), nullable=False)
    appointment_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    notes: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(50), default="Scheduled")

    pet: Mapped['Pets'] = relationship('Pets', back_populates='appointments')
    vet: Mapped['Vets'] = relationship('Vets', back_populates='appointments')


sarah = Owners(name='Sarah Mitchell', phone='(415) 672-3890', email='sarah.mitchell@email.com')
james = Owners(name='James Carter', phone='(312) 845-2294', email='james.carter@email.com')
olivia = Owners(name='Olivia Ramirez', phone='(206) 913-4578', email='olivia.ramirez@email.com')

# pets = [
#     Pets(name="Buddy", species="Dog", breed="Golden Retriever", age=3, owner_id=1),
#     Pets(name="Whiskers", species="Cat", breed="Siamese", age=2, owner_id=1),
#     Pets(name="Luna", species="Dog", breed="French Bulldog", age=4, owner_id=2),
#     Pets(name="Mochi", species="Cat", breed="Scottish Fold", age=1, owner_id=2),
#     Pets(name="Kiwi", species="Bird", breed="Parakeet", age=2, owner_id=3),
#     Pets(name="Oreo", species="Rabbit", breed="Mini Rex", age=5, owner_id=3),
# ]

# vets = [
#     Vets(name="Dr. Daniel Spencer", specialization="General", email="daniel.spencer@petclinic.com"),
    
# ]

# appointments = [
#     # Buddy (Dog) with Dr. Emily - already done
#     Appointments(pet_id=1, vet_id=1, appointment_date=datetime(2025, 7, 15, 10, 0), notes="Annual wellness exam", status="Cancelled"),
#     Appointments(pet_id=2, vet_id=2, appointment_date=datetime(2025, 7, 18, 14, 0), notes="Rabies vaccination", status="Completed"),
#     Appointments(pet_id=6, vet_id=2, appointment_date=datetime(2025, 9, 2, 16, 0), notes="Pre-surgery exam", status="Scheduled")
# ]

appt_new = Appointments(pet_id=1, vet_id=3, appointment_date=datetime(2025, 9, 10, 11, 0),notes="General health check, weight monitoring",status="Scheduled")

session.add(appt_new)
session.commit()


Base.metadata.create_all(bind=engine)