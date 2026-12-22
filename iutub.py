
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nome script: <nome_file>.py
Descrizione: <breve descrizione di cosa fa il programma>

Autore: Marco Fumagalli
Data: 22/12/2026
Versione: 0.1.0
Licenza: MIT (Free / Open Source Software)

Copyright (c) 2026 Marco Fumagalli

È concesso il permesso, a titolo gratuito, a chiunque ottenga una copia
di questo software e dei file di documentazione associati (il "Software"),
di trattare il Software senza restrizioni, inclusi senza limitazione i diritti
di usare, copiare, modificare, unire, pubblicare, distribuire, concedere in
sublicenza e/o vendere copie del Software, e di permettere alle persone a cui
è fornito il Software di farlo, alle seguenti condizioni:

L'avviso di copyright di cui sopra e questo avviso di permesso devono essere
inclusi in tutte le copie o porzioni sostanziali del Software.

IL SOFTWARE È FORNITO "COSÌ COM'È", SENZA GARANZIA DI ALCUN TIPO, ESPRESSA
O IMPLICITA, INCLUSE MA NON LIMITATE LE GARANZIE DI COMMERCIABILITÀ,
IDONEITÀ PER UN PARTICOLARE SCOPO E NON VIOLAZIONE.
"""

import yt_dlp

# URL del video da scaricare
url = "https://www.youtube.com/watch?v=yWAW1zlGiYc"

# Opzioni per il download
ydl_opts = {
    'format': 'bestvideo+bestaudio/best',  # Scarica la migliore qualità disponibile
    'outtmpl': '%(title)s.%(ext)s',         # Nome file: titolo del video + estensione
    'merge_output_format': 'mp3',           # Forza l'output in mp3
}

# Scarica il video
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("✅ Download completato!")
