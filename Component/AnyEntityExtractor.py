from rasa.engine.graph import ExecutionContext, GraphComponent
from rasa.engine.recipes.default_recipe import DefaultV1Recipe
from rasa.engine.storage.resource import Resource
from rasa.engine.storage.storage import ModelStorage
from rasa.shared.nlu.constants import ENTITIES, TEXT
from rasa.shared.nlu.training_data.message import Message
from typing import Dict, Text, Any, List

@DefaultV1Recipe.register(
    DefaultV1Recipe.ComponentType.ENTITY_EXTRACTOR, is_trainable=False
)
class AnyEntityExtractor(GraphComponent):
    def __init__(
        self,
        config: Dict[Text, Any],
        model_storage: ModelStorage,
        resource: Resource,
        execution_context: ExecutionContext,
    ) -> None:
        self.component_config = config
        self.model_storage = model_storage
        self.resource = resource
        self.execution_context = execution_context

    @classmethod
    def create(
        cls,
        config: Dict[Text, Any],
        model_storage: ModelStorage,
        resource: Resource,
        execution_context: ExecutionContext,
    ) -> "AnyEntityExtractor":
        return cls(config, model_storage, resource, execution_context)

    def process(self, messages: List[Message]) -> List[Message]:
        for message in messages:
            entities = self.extract_entities(message)
            message.set(ENTITIES, entities, add_to_output=True)
        return messages

    def extract_entities(self, message: Message) -> List[Dict[Text, Any]]:
        text = message.get(TEXT)  # Utilisez get pour éviter AttributeError
        if text is None:
            return []  # Retourne une liste vide si le texte n'existe pas
        entities = [{
            "start": 0,
            "end": len(text),
            "value": text,
            "entity": "username",
            "confidence": 1.0,
            "extractor": "AnyEntityExtractor"
        }]
        return entities