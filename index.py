import smtplib
import os

from dotenv import load_dotenv
from email.message import EmailMessage
from helpers import (
    enviar_email
)
load_dotenv()

EMAIL_REMETENTE = os.getenv('EMAIL_REMETENTE')
SENHA_REMETENTE = os.getenv('SENHA_REMETENTE')
EMAIL_DESTINATARIO = os.getenv('EMAIL_DESTINATARIO')

# 2. Criando a estrutura do e-mail
msg = EmailMessage()
msg['Subject'] = "E-mail Automático via Python 🐍"
msg['From'] = EMAIL_REMETENTE
msg['To'] = EMAIL_DESTINATARIO
msg.set_content("Olá!\n\n teste victor")

# 3. Enviando o e-mail via servidor SMTP (Exemplo: Gmail)
enviar_email(EMAIL_REMETENTE, SENHA_REMETENTE, msg)