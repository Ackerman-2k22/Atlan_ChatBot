from typing import Any, Text, Dict, List
from rasa_sdk.events import SlotSet, EventType
from rasa_sdk import Action, Tracker, FormValidationAction
from rasa_sdk.executor import CollectingDispatcher

from typing import Any, Text, Dict, List
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

class ActionAskConfirmation(Action):
    def name(self) -> Text:
        return "action_ask_confirmation"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # Get the last user message as reformulation
        reformulation = tracker.latest_message.get("text", "Désolé, je n'ai pas pu récupérer la reformulation de votre problème.")

        message = f"D'accord, voici la description que vous souhaiter fournir : {reformulation}. C'est bien de ça qu'il s'agit ?"

        dispatcher.utter_message(text=message)

        return []