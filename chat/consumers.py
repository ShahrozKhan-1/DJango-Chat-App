from channels.generic.websocket import AsyncWebsocketConsumer
import json
from chat.models import Message, ChatRoom
from channels.db import database_sync_to_async


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        if self.scope["user"].is_anonymous:
            await self.close()
            return
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f"chat_{self.room_name}"

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()


    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    
    async def receive(self, text_data):
        text_data = json.loads(text_data)
        content = text_data.get("content")
        message = await self.save_messages(content)
        print("content: ", content)

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type":"chat_message",
                "content":message.content,
                "sender":message.sender.username,
                "timestamp":message.timestamp.strftime("%H:%M %p, %b %d")
            }
        )

    
    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "content": event["content"],
            "sender":event["sender"],
            "timestamp":event["timestamp"]
            }))


    @database_sync_to_async
    def save_messages(self, content):
        room = ChatRoom.objects.get(room_name=self.room_name)

        return Message.objects.create(
            content=content,
            sender=self.scope["user"],
            room=room
        )