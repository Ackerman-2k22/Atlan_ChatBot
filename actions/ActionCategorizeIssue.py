from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher


class ActionCategorizeIssue(Action):
    def name(self) -> Text:
        return "action_categorize_issue"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        intent_description_event = None

        for event in reversed(tracker.events):
            if event.get('parse_data') and event['parse_data'].get('intent', {}).get('name') == 'incident_description':
                intent_description_event = event
                break

        if intent_description_event:
            category = intent_description_event['parse_data']['entities'][0]['value']
        issue_categories = {
            "piraté": "problème de sécurité",
            "bloqué": "compte bloqué",
            "transactions": "problème de transactions",
            "carte": "problème de carte",
            "virement": "problème de virement",
            "compte": "problème de compte",
            "fraude": "soupçon de fraude",
            "email": "email suspect",
            "activité": "activité suspecte",
            "solde": "problème de solde",
            "code PIN": "problème de code PIN"
        }

        if category in issue_categories:
            issue_category = issue_categories[category]
            dispatcher.utter_message(text=f"J'ai identifié votre problème comme étant un {issue_category}.")
        else:
            dispatcher.utter_message(text="Je ne parviens pas à identifier la catégorie de votre problème.")

        return []
