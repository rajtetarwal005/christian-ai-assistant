class ConversationMemory:

    def __init__(self):
        self.memory_store = {}

    def create_conversation(
        self,
        conversation_id: str
    ):
        if conversation_id not in self.memory_store:

            self.memory_store[
                conversation_id
            ] = {
                "denomination": None,
                "history": []
            }

    def add_message(
        self,
        conversation_id: str,
        role: str,
        content: str
    ):
        self.create_conversation(
            conversation_id
        )

        self.memory_store[
            conversation_id
        ]["history"].append(
            {
                "role": role,
                "content": content
            }
        )

    def set_denomination(
        self,
        conversation_id: str,
        denomination: str
    ):
        self.create_conversation(
            conversation_id
        )

        self.memory_store[
            conversation_id
        ]["denomination"] = denomination

    def get_denomination(
        self,
        conversation_id: str
    ):
        self.create_conversation(
            conversation_id
        )

        return self.memory_store[
            conversation_id
        ]["denomination"]

    def get_history(
        self,
        conversation_id: str
    ):
        self.create_conversation(
            conversation_id
        )

        return self.memory_store[
            conversation_id
        ]["history"]