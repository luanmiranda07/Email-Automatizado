import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from time import sleep


EMAIL_REMETENTE = "" #seu email
SENHA_APP = ""  # senha do app gerada


df = pd.read_excel('dados_pagamento_atualizadoo.xlsx')
df.columns = df.columns.str.strip()
nao_pagos = df[df['Status de Pagamento'].str.strip().str.lower() == 'não pago']
lista_email = nao_pagos['Email'].tolist()
lista_nome = nao_pagos['Nome'].tolist()


server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(EMAIL_REMETENTE, SENHA_APP)

# 📤 Envia e-mails
for nome, email in zip(lista_nome, lista_email):
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_REMETENTE
        msg['To'] = email
        msg['Subject'] = "Conta a pagar"

        corpo = f"""
            <html>
                <body>
                    <p>Olá <strong>{nome}</strong>,</p>
                    <p>Este é um lembrete amigável de que sua conta ainda <strong>não foi paga</strong>.</p>
                    <p>Por favor, entre em contato caso tenha dúvidas.</p>
                    <br>
                    <p>Atenciosamente,<br><em>Equipe Miranda</em></p>
                </body>
            </html>
            """

        msg.attach(MIMEText(corpo, 'html'))

        server.send_message(msg)
        print(f"✅ E-mail enviado para {nome} - {email}")
        sleep(1)

    except Exception as e:
        print(f"❌ Falha ao enviar para {nome} - {email}")
        print(f"Erro: {e}")
        
print("FIM DO PROGRAMA...")


server.quit()
