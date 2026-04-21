from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

class ActionExtractUsername(Action):
    def name(self) -> Text:
        return "action_extract_username"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # Extraction du texte complet du dernier message de l'utilisateur
        user_message = tracker.latest_message.get('text')
        prefix = "mon nom d'utilisateur est"

        # Vérifier si le message commence par le préfixe attendu
        if user_message.lower().startswith(prefix):
            # Extraire le nom d'utilisateur
            username = user_message[len(prefix):].strip()
            return [SlotSet("username", username)]
        else:
            dispatcher.utter_message(text="Je n'ai pas compris. Veuillez commencer par 'mon nom d'utilisateur est'.")
            return []