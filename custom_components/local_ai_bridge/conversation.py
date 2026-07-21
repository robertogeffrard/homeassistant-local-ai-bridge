"""Conversation platform for Local AI Bridge."""

from __future__ import annotations

from homeassistant.components import conversation
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import intent
from homeassistant.helpers.entity_platform import (
    AddConfigEntryEntitiesCallback,
)

from .api import LocalAIBridgeClient
from .const import DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the Local AI Bridge conversation entity."""

    client: LocalAIBridgeClient = hass.data[DOMAIN][entry.entry_id]

    async_add_entities(
        [
            LocalAIBridgeConversationEntity(client),
        ]
    )


class LocalAIBridgeConversationEntity(conversation.ConversationEntity):
    """Conversation entity for Local AI Bridge."""

    _attr_name = "Local AI Bridge"

    def __init__(self, client: LocalAIBridgeClient) -> None:
        """Initialize the conversation entity."""
        self._client = client

    @property
    def supported_languages(self):
        return ["en", "en-US"]
    
    async def _async_handle_message(
        self,
        user_input: conversation.ConversationInput,
        chat_log: conversation.ChatLog,
    ) -> conversation.ConversationResult:
        """Handle an incoming message."""

        speech = await self._client.chat(user_input.text)

        chat_log.async_add_assistant_content_without_tools(
            conversation.AssistantContent(
                agent_id=user_input.agent_id,
                content=speech,
            )
        )

        response = intent.IntentResponse(language=user_input.language)
        response.async_set_speech(speech)

        return conversation.ConversationResult(
            conversation_id=None,
            response=response,
            continue_conversation=False,
        )