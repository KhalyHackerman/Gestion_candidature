# Gestion_candidature
Suivi et archivage automatique des differentes candidatures grâce au NLP

# Contexte
Dans le cadre de ma recherche d'emploi, il m'est utile de conserver une trace de toute mes candidatures passées. 
J'ai donc décidé d'automatiser ce processus en utilisant le NLP et python 

# Quoi ? 
Mon code recherche tous les mails de candidature dans une boîte définie et extrait les détails de la candidature tels que l'entreprise, le poste, la date et la plateforme utilisée pour postuler puis les enregistre dans un fichier csv.
Cela est possible grâce à des regex (expressions régulières) qui permettent de reconnaître des patterns dans un texte et tirent donc profit de la structure spéciale de ces mails. 

# Travaux Futurs
Même si les regex font déjà une grande partie du travail, il est compliqué de les utiliser une fois la structure des mails devenue plus vague comme dans le cas de candidature spontanée ou venant de sources différentes que les plateformes connues. 
Je souhaite donc ajouter des techniques de NLP plus avancées  pour prendre aussi en compte ces formats approximatifs mais quand même très ressemblants.
Je pense que l'outil le plus approprié pour ce but est spaCY, un module python de NLP au niveau industriel.

[EN]
# Application_Management
Automatic tracking and archiving of various job applications using NLP

# Background
As part of my job search, it is useful for me to keep a record of all my past applications.
I have therefore decided to automate this process using NLP and Python

# What?
My code searches for all application emails in a specified inbox and extracts the application details – such as the company, the role, the date and the platform used to apply – then saves them to a CSV file.
This is made possible by regexes (regular expressions), which recognise patterns in text and thus take advantage of the specific structure of these emails.

# Future Work
Although regex already do much of the work, they are difficult to use once the structure of the emails becomes less defined, as is the case with unsolicited applications or those coming from sources other than well-known platforms.
I therefore wish to add more advanced NLP techniques to also account for these less structured but still very similar formats.
I believe the most suitable tool for this purpose is spaCY, an industry-standard Python NLP module.
