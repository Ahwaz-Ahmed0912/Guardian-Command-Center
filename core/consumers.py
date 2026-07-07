import json
from channels.generic.websocket import AsyncWebsocketConsumer

class DispatchConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # We will use a single global group for all dispatch updates for now.
        # In a production environment, we could use emergency_id to scope groups.
        self.group_name = 'dispatch_updates'

        # Join the global dispatch group
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # Leave the global dispatch group
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )

    # Receive message from WebSocket
    async def receive(self, text_data):
        # We generally expect one-way communication (server -> client) for pipeline updates,
        # but if we need to receive messages, handle them here.
        pass

    # Receive message from room group
    async def dispatch_update(self, event):
        message = event['message']

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'type': 'dispatch_update',
            'message': message
        }))

    async def ai_engine_update(self, event):
        message = event['message']
        await self.send(text_data=json.dumps({
            'type': 'ai_engine_update',
            'message': message
        }))

