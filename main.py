import sys
import time

import dotenv
dotenv.load_dotenv()
import os
import pprint
import re
import pandas as pd

PASS = os.getenv("GMAIL_APP_PASSWORD")
ADDRESS = os.getenv("GMAIL_ADDRESS")
try :
    df = pd.read_csv('data/candidat_multiplateforme.csv')
except:
    df = pd.DataFrame(columns=['entreprise', 'poste', 'date','plateforme'])
    df.to_csv('data/candidat_multiplateforme.csv',index=False)

df = pd.read_csv('data/candidat_multiplateforme.csv')
if df.empty:
    df.columns = ['entreprise', 'poste', 'date','plateforme']
# pip install imap-tools
from imap_tools import MailBox, AND

#LinkedIn treatment
with MailBox("imap.gmail.com").login(ADDRESS, PASS) as mb:
    emails = [
        {"subject": msg.subject, "from": msg.from_, "date": msg.date,'text':msg.text or msg.html}
        for msg in mb.fetch(AND(from_='jobs-noreply@linkedin.com',subject='candidature a'),reverse=True,charset='UTF-8')
    ]



print(len(emails), "emails fetched")


for email in emails:
    match = re.search(r'votre candidature a été envoyée à([\w|\s]+)$', email["subject"])
    if match:
        entreprise = match.group(1).strip()
        card = email["text"].split(entreprise)
        poste = card[1].strip()
        date = email["date"]
        plateforme = 'LinkedIn'
        df.loc[len(df)] = [entreprise, poste, date,plateforme]

#ictjobs
with MailBox("imap.gmail.com").login(ADDRESS, PASS) as mb:
    emails = [
        {"subject": msg.subject, "from": msg.from_, "date": msg.date,'text':msg.text or msg.html}
        for msg in mb.fetch(AND(from_='my@email.ictjob.be',subject='candidature a'),reverse=True,charset='UTF-8')
    ]



print(len(emails), "emails fetched")
for email in emails:
    print(email["text"])
    match = re.search(r'"(.+)\s-\s(.+)"', email["text"])
    if match:
        print('match:', match)
        print(match.groups())
        entreprise,poste = match.groups()
        date = email["date"]
        plateforme = 'ictjobs'
        df.loc[len(df)] = [entreprise, poste, date,plateforme]

df.to_csv('data/candidat_multiplateforme.csv',index=False)



