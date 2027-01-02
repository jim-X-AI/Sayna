import asyncio
from websockets.asyncio.server import serve
from sayna_mvp_v1.contracts.request import Outcome
from sayna_mvp_v1.support.errors_translator import WhatsappFailureReason, GroqFailureReason

class PresentationManager:
    PRESENTATION_ERROR_MAP = {
        WhatsappFailureReason.MULTIPLE_EXACT_CHATS_FOUND: "Multiple chats with the exact requested name were found.",
        WhatsappFailureReason.NO_MESSAGES_FOUND: "No messages were found in the requested chat.",
        WhatsappFailureReason.CHAT_NOT_FOUND: "Couldn't find the requested chat.",
        WhatsappFailureReason.WHATSAPP_UNAVAILABLE: "WhatsApp is currently unavailable.",
        WhatsappFailureReason.ACTION_FAILED: "The requested action couldn't be completed.",
        GroqFailureReason.NETWORK_ERROR: "I'm having trouble connecting to the internet. Please check your network "
                                         "connection and try again."

    }
    def __init__(self, request_coordinator):
        self._request_coordinator = request_coordinator

    def start(self):
        asyncio.run(self._start_server())

    async def _start_server(self):
        async with serve(handler=self._handle_client, host="127.0.0.1", port=8765):
            print("Server listening on ws://127.0.0.1:8765 ")
            await asyncio.Future()
    def display_outcome(self, outcome: Outcome) -> str:
        pass

    def _outcome_interpretation(self, outcome):
        if outcome.success and outcome.content is None:
            return f"Successfully sent message to {outcome.chat}"
        elif outcome.success:
            return outcome.content
        if not outcome.success:


    def request_clarification(self, question):
        pass

    def show_workflow_state(self, state):
        pass

    async def _handle_client(self, websocket):
        print("Client connected")
        async for message in websocket:
            print(message)
