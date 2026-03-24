import sys
import smtplib
from email.message import EmailMessage


def send_mail(mailserver, port, sender, receiver, subject, body):
    try:
        msg = EmailMessage()
        msg["From"] = sender
        msg["To"] = receiver
        msg["Subject"] = subject
        msg.set_content(body)

        with smtplib.SMTP(mailserver, port) as server:
            server.send_message(msg)

        print("Mail erfolgreich gesendet")

    except Exception as e:
        print(f"Fehler beim Mailversand: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 7:
        print(
            "Usage: python send_mail.py "
            "<mailserver> <port> <sender> <receiver> <subject> <text>"
        )
        sys.exit(1)

    mailserver = sys.argv[1]
    port = int(sys.argv[2])
    sender = sys.argv[3]
    receiver = sys.argv[4]
    subject = sys.argv[5]
    body = sys.argv[6]

    send_mail(mailserver, port, sender, receiver, subject, body)