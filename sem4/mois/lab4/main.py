import asyncio
import json
import random
from spade.agent import Agent
from spade.behaviour import OneShotBehaviour, CyclicBehaviour
from spade.message import Message

CLIENT_JID = "client_agent@localhost"
CLIENT_PASS = ""

MANAGER_JID = "manager_agent@localhost"
MANAGER_PASS = ""

SCORING_JID = "scoring_agent@localhost"
SCORING_PASS = ""

class ScoringAgent(Agent):
    class ProcessApplicationBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)
            if msg:
                print(f"[Scoring] Получена заявка на проверку от {msg.sender}")
                application = json.loads(msg.body)

                amount = application.get("amount", 0)
                chance = 0.8 if amount < 100000 else 0.4
                is_approved = random.random() < chance
                
                application["status"] = "APPROVED" if is_approved else "REJECTED"

                reply = Message(to=str(msg.sender))
                reply.set_metadata("performative", "inform")
                reply.body = json.dumps(application)
                
                await self.send(reply)
                print(f"[Scoring] Вердикт вынесен ({application['status']}) и отправлен менеджеру.")

    async def setup(self):
        print(f"[Scoring] Агент запущен: {self.jid}")
        b = self.ProcessApplicationBehaviour()
        self.add_behaviour(b)


class ManagerAgent(Agent):
    class RouteBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=10)
            if msg:
                data = json.loads(msg.body)
                
                if data.get("status") == "NEW":
                    print(f"[Manager] Получена новая заявка от {msg.sender}. Передаю в отдел скоринга.")
                    data["client_jid"] = str(msg.sender)
                    
                    forward_msg = Message(to=SCORING_JID)
                    forward_msg.set_metadata("performative", "request")
                    forward_msg.body = json.dumps(data)
                    await self.send(forward_msg)
                
                elif data.get("status") in ["APPROVED", "REJECTED"]:
                    print(f"[Manager] Получен ответ от скоринга. Передаю клиенту.")
                    client_jid = data.pop("client_jid") 
                    
                    reply_msg = Message(to=client_jid)
                    reply_msg.set_metadata("performative", "inform")
                    reply_msg.body = json.dumps(data)
                    await self.send(reply_msg)

    async def setup(self):
        print(f"[Manager] Агент запущен: {self.jid}")
        b = self.RouteBehaviour()
        self.add_behaviour(b)


class ClientAgent(Agent):
    class SendApplicationBehaviour(OneShotBehaviour):
        async def run(self):
            application_data = {
                "id": random.randint(1000, 9999),
                "client_name": "Egor",
                "amount": 75000,
                "purpose": "Покупка оборудования",
                "status": "NEW"
            }
            
            msg = Message(to=MANAGER_JID)
            msg.set_metadata("performative", "request")
            msg.body = json.dumps(application_data)
            
            await self.send(msg)
            print(f"[Client] Заявка #{application_data['id']} на сумму {application_data['amount']} отправлена менеджеру.")

    class ReceiveResultBehaviour(CyclicBehaviour):
        async def run(self):
            msg = await self.receive(timeout=5)
            if msg:
                result = json.loads(msg.body)
                print(f"[Client] Ура/Увы! Пришел ответ по заявке #{result['id']}: {result['status']}")
                await self.agent.stop()

    async def setup(self):
        print(f"[Client] Агент запущен: {self.jid}")
        self.add_behaviour(self.SendApplicationBehaviour())
        self.add_behaviour(self.ReceiveResultBehaviour())

async def main():
    scoring_agent = ScoringAgent(SCORING_JID, SCORING_PASS)
    manager_agent = ManagerAgent(MANAGER_JID, MANAGER_PASS)
    client_agent = ClientAgent(CLIENT_JID, CLIENT_PASS)

    await scoring_agent.start(auto_register=True)
    await manager_agent.start(auto_register=True)
    
    await asyncio.sleep(2)
    
    await client_agent.start(auto_register=True)

    while client_agent.is_alive():
        try:
            await asyncio.sleep(1)
        except KeyboardInterrupt:
            break

    await manager_agent.stop()
    await scoring_agent.stop()
    print("Работа системы завершена.")

if __name__ == "__main__":
    spade_run = asyncio.run(main())