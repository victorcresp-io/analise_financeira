# Funções para o serviço de enviar Email

import smtplib

def enviar_email(EMAIL_REMETENTE, SENHA_REMETENTE, msg):

    try:
        print("Conectando ao servidor...")
    # Usamos a porta 465 para conexões SSL diretas
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_REMETENTE, SENHA_REMETENTE)
            print("Autenticado com sucesso! Enviando...")
            smtp.send_message(msg)
            print("E-mail enviado com sucesso!")
    except Exception as e:
        print(f"Erro ao enviar e-mail: {e}")