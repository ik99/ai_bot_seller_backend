from sqlalchemy import Column, String, Integer, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class Person(Base):
    __tablename__ = "person"
    unique_id = Column(Integer, primary_key=True, index=True)
    surname = Column(String)
    name = Column(String)
    father_name = Column(String)

    client = relationship("Client", back_populates="person")

class Organization(Base):
    __tablename__ = "organization"
    unique_id = Column(Integer, primary_key=True)
    name = Column(String)

class Client(Base):
    __tablename__ = "client"
    unique_id = Column(Integer, primary_key=True)
    person_id = Column(Integer, ForeignKey("person.unique_id"))
    organization_id = Column(Integer, ForeignKey("organization.unique_id"))
    email = Column(String)
    phone_number = Column(String)

    person = relationship("Person", back_populates="client")
    dialogs = relationship("Dialog", back_populates="client")
    needs = relationship("Need", back_populates="client")

class Dialog(Base):
    __tablename__ = "dialog"
    unique_id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("client.unique_id"))
    bot_id = Column(Integer, ForeignKey("bot.unique_id"))
    status = Column(String)
    begin_timestamp = Column(DateTime, server_default=func.now())
    end_timestamp = Column(DateTime)
    
    client = relationship("Client", back_populates="dialogs")
    messages = relationship("Message", back_populates="dialog")

class Message(Base):
    __tablename__ = "message"
    unique_id = Column(Integer, primary_key=True)
    dialog_id = Column(Integer, ForeignKey("dialog.unique_id"))
    text = Column(Text)
    timestamp = Column(DateTime, server_default=func.now())
    
    dialog = relationship("Dialog", back_populates="messages")

class Need(Base):
    __tablename__ = "need"
    unique_id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("client.unique_id"))
    need_description = Column(Text)
    need_class = Column(String)
    
    client = relationship("Client", back_populates="needs")

class Bot(Base):
    __tablename__ = "bot"
    unique_id = Column(Integer, primary_key=True)
