import asyncio
from websockets.asyncio.server import serve
from sayna_mvp_v1.contracts.request import Outcome

class PresentationManager:
    def __init__(self, request_coordinator):
        self._request_coordinator = request_coordinator

    def start(self):
        asyncio.run(self._start_server())

    async def _start_server(self):
        async with serve(handler=self._handle_client, host="127.0.0.1", port=8765):
            print("Server listening on ws://127.0.0.1:8765 ")
            await asyncio.Future()
    def display_outcome(self, outcome: Outcome) -> str:
        if outcome.success and outcome.content is None:
            return "Message sent ."
        elif outcome.success:
            return outcome.content
        if not outcome.success:
            if outcome.failure_reason == ""

    def _outcome_interpretation(self, outcome):
        pass
    def request_clarification(self, question):
        pass

    def show_workflow_state(self, state):
        pass

    async def _handle_client(self, websocket):
        print("Client connected")
        async for message in websocket:
            print(message)
