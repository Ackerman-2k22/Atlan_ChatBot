# This files contains your custom actions which can be used to run
# custom Python code.
#
# See this guide on how to implement these action:
# https://rasa.com/docs/rasa/custom-actions


# This is a simple example for a custom action which utters "Hello World!"
import random
import string
from rasa_sdk.events import SlotSet, EventType
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime, timedelta

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from typing import Any, Dict, List, Text
from rasa_sdk.events import SlotSet

#
#
# class ActionHelloWorld(Action):
#
#     def name(self) -> Text:
#         return "action_hello_world"
#
#     def run(self, dispatcher: CollectingDispatcher,
#             tracker: Tracker,
#             domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
#
#         dispatcher.utter_message(text="Hello World!")
#
#         return []


Base = declarative_base()

class Client(Base):
    __tablename__ = 'clients'
    client_id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    phone_number = Column(String, unique=True)
    incidents = relationship("Incident", back_populates="client")

class Incident(Base):
    __tablename__ = 'incidents'
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey('clients.client_id'))
    client = relationship("Client", back_populates="incidents")
    incident_number = Column(String, unique=True)
    description = Column(String, default="")
    category = Column(String, default="")
    status = Column(String, default="en attente")
    assigned_agent = Column(String, default="non attribué")
    created_at = Column(DateTime, default=datetime.now)
    comment = Column(String, default="")
    resolved_at = Column(DateTime, default=None) 
    

# Create the database engine
engine = create_engine('postgresql://postgres:1234@localhost:5432/rasa')

# Create all tables
Base.metadata.create_all(engine)

# Create a session factory
Session = sessionmaker(bind=engine)

utc_offset = timedelta(hours=1)
class SaveUserInputToDatabase(Action):
    def name(self) -> Text:
        return "action_register_issue"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[EventType]:

        # Get the text of the message associated with the intent "incident_description"
        description = None
        for event in reversed(tracker.events):
            if event.get('parse_data') and event['parse_data'].get('intent', {}).get('name') == 'incident_description':
                description = event['text']
                break
        # Get the username,category & date
        phone_number = tracker.get_slot("phone_number")
        username = tracker.get_slot("username")
        category = tracker.get_slot("category")
        created_at = datetime.utcnow() + utc_offset

        # Check if the "username" & the "phone_number" are availables
        if not username:
            dispatcher.utter_message(
                text="Désolé, je n'ai pas pu avoir votre nom d'utilisateur. Veuillez réessayer.")
            return []
        
        if not phone_number:
            dispatcher.utter_message(
                text="Désolé, je n'ai pas pu avoir votre numéro de téléphone. Veuillez réessayer.")
            return []

        session = Session()

        # Retrieve the user from the database or create a new user if it doesn't exist
        client = session.query(Client).filter_by(username=username).first()
        if not client:
            client = Client(username=username, phone_number=phone_number)
            session.add(client)
            session.commit()
        else:
            # Mise à jour du numéro de téléphone si le client existe déjà
            client.phone_number = phone_number

        # Generate a unique 6-character incident number
        incident_number = self.generate_incident_number(session)

        # Create a new incident associated with the user
        new_incident = Incident(client=client, incident_number=incident_number, description=description, category=category, created_at=created_at)
        new_incident.status = "en attente"
        new_incident.assigned_agent = "non attribué"
        new_incident.comment = "aucun commentaire"
        session.add(new_incident)
        session.commit()

        # Add a response to the dispatcher
        dispatcher.utter_message(text=f"Votre incident a été enregistré! Votre numéro d'incident est {incident_number}.")

        return [
            SlotSet("incident_number", incident_number),
            SlotSet("phone_number", None),
            SlotSet("username", None),
            SlotSet("category", None),
            # Ajoutez ici d'autres slots à réinitialiser si nécessaire
        ]

    def generate_incident_number(self, session):
        while True:
            incident_number = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
            existing_incident = session.query(Incident).filter_by(incident_number=incident_number).first()
            if not existing_incident:
                return incident_number
            


