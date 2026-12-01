import sys

import dotenv
dotenv.load_dotenv()
import os
import pprint
import re
import pandas as pd

PASS = os.getenv("GMAIL_APP_PASSWORD")

try :
    df = pd.read_csv('data/candidat.csv')
except:
    df = pd.DataFrame(columns=['entreprise', 'poste', 'date'])
    df.to_csv('data/candidat.csv',index=False)

df = pd.read_csv('data/candidat.csv')
if df.empty:
    df.columns = ['entreprise', 'poste', 'date']
# pip install imap-tools
from imap_tools import MailBox, AND

with MailBox("imap.gmail.com").login("khalymbengue11811225@gmail.com", PASS) as mb:
    emails = [
        {"subject": msg.subject, "from": msg.from_, "date": msg.date,'text':msg.text or msg.html}
        for msg in mb.fetch(AND(from_='jobs-noreply@linkedin.com',subject='candidature a'),reverse=True,charset='UTF-8')
    ]



print(len(emails), "emails fetched")


for email in emails:
    match = re.search('votre candidature a été envoyée à([\w|\s]+)$', email["subject"])
    if match:
        print('222')
        entreprise = match.group(1).strip()
        card = email["text"].split(entreprise)
        poste = card[1].strip()
        date = email["date"]
        df.loc[len(df)] = [entreprise, poste, date]

df.to_csv('data/candidat.csv',index=False)



