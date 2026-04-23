class MailServer:
    def __init__(self):
        self.inbox = {}

    def receive_mail(self, mail):
        if mail.to_address not in self.inbox:
            self.inbox[mail.to_address] = []
        self.inbox[mail.to_address].append(mail)

    def get_mail(self, address):
        return self.inbox.pop(address, [])

class MailClient:
    def __init__(self, server, user):
        self.server = server
        self.user = user

    def send_mail(self, to_address, text):
        mail = Mail(self.user, to_address, text)
        self.server.receive_mail(mail)

    def receive_mail(self):
        messages = self.server.get_mail(self.user)
        return [m.text for m in messages]

class Mail:
    def __init__(self, from_address, to_address, text):
        self.from_address = from_address
        self.to_address = to_address
        self.text = text


google = MailServer()

alice = MailClient(google, "alice@mail.com")
bob = MailClient(google, "bob@mail.com")

alice.send_mail("bob@mail.com", "Привет! Как дела?")
alice.send_mail("bob@mail.com", "Забыла спросить про лабу.")

bobs_messages = bob.receive_mail()
print(f"Сообщения Боба: {bobs_messages}") 

print(f"Повторная проверка: {bob.receive_mail()}")
