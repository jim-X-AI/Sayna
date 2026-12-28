class PresentationManager:
    def __init__(self, request_coordinator, presentation_layer):
        self._request_coordinator = request_coordinator
        self._presentation_layer = presentation_layer

    def start(self):
        pass

    def display_outcome(self, outcome):
        pass

    def request_clarification(self, question):
        pass

    def show_workflow_state(self, state):
        pass

    def submit_audio(self, audio):
        pass
