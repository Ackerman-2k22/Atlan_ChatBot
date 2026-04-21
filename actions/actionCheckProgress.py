from rasa_sdk.events import SlotSet, EventType
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from typing import Any, Dict, List, Text
from .actions import Incident, Session


class ActionCheckProgress(Action):
    def name(self) -> Text:
        return "action_check_progress"

    def run(self, dispatcher: CollectingDispatcher,
             tracker: Tracker,
             domain: Dict[Text, Any]) -> List[EventType]:
        
        # Récupérer le numéro d'incident à partir du slot ou du message de l'utilisateur
        incident_number = tracker.get_slot("incident_number")
        if incident_number is None:
            # Vous pouvez ajuster cette partie pour récupérer le numéro d'incident d'une autre manière si nécessaire
            dispatcher.utter_message(text="Je suis désolé, mais je n'ai pas pu trouver le numéro d'incident. Pouvez-vous le fournir à nouveau ?")
            return []

        session = Session()

        # Rechercher l'incident dans la base de données
        incident = session.query(Incident).filter_by(incident_number=incident_number).first()
        if incident is None:
            dispatcher.utter_message(text=f"Aucun incident trouvé avec le numéro {incident_number}.")
            return []

        # Préparer le message avec les informations de l'incident
        info_message = (
            f"Statut de l'incident {incident_number}:\n"
            f"Statut: {incident.status}\n"
            f"Commentaires: {incident.comment}\n"
            f"Agent assigné: {incident.assigned_agent}"
        )

        dispatcher.utter_message(text=info_message)

        return [            
            SlotSet("incident_number", incident_number),
            SlotSet("phone_number", None),
            SlotSet("username", None),
            SlotSet("category", None),
            ]