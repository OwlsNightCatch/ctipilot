---
title: "Supply Chain Attack: installer malevolo di NoMachine Personal Edition per Windows distribuito attraverso il server ufficiale di download"
url: https://www.acn.gov.it/portale/w/supply-chain-attack-installer-malevolo-di-nomachine-personal-edition-per-windows-distribuito-attraverso-il-server-ufficiale-di-download
hostname: acn.gov.it
description: Il team di sicurezza di NoMachine ha segnalato la compromissione di un proprio server di distribuzione utilizzato per il download di NoMachine Personal Edition per Windows. Tra il 19 novembre 2026 alle 13:43 UTC e il 20 novembre 2026 alle 10:00 UTC, il pacchetto di installazione nomachine-personal-edition_10.2.3_1_x64.exe è stato alterato da attori malevoli e distribuito con codice dannoso incorporato.
sitename: ACN
date: "2026-11-24"
tags: ['nomachine', 'supply chain attack', 'alert e bollettini', 'bollettino']
fingerprint: e9ed9519bc0fa53d
language: it
image: https://www.acn.gov.it/portale/documents/20119/1385171/Generic_SupplyChainAttack.webp/2b4b1c7b-f4f7-a410-332d-bdab451aff6b?version=1.0&t=1795519024345&download=true
pagetype: website
filedate: "2026-11-29"
---
## Supply Chain Attack: installer malevolo di NoMachine Personal Edition per Windows distribuito attraverso il server ufficiale di download

**Bollettino**

BL02/261124/CSIRT-ITA

## Sintesi

Il team di sicurezza di NoMachine ha segnalato la compromissione di un proprio server di distribuzione utilizzato per il download di NoMachine Personal Edition per Windows. Tra il 19 novembre 2026 alle 13:43 UTC e il 20 novembre 2026 alle 10:00 UTC, il pacchetto di installazione `nomachine-personal-edition_10.2.3_1_x64.exe` è stato alterato da attori malevoli e distribuito con codice dannoso incorporato. L'incidente è riconducibile alla compromissione dell'infrastruttura del provider di hosting e non a vulnerabilità del software NoMachine.

L'evento rappresenta un tipico attacco alla supply chain software, nel quale il malware viene distribuito attraverso un canale ufficiale e considerato affidabile dagli utenti.

## Descrizione e potenziali impatti

Il team di sicurezza di NoMachine ha rilevato evidenze di manomissione del pacchetto di installazione NoMachine Personal Edition for Windows 10.2.3\_1 x64 distribuito attraverso la propria infrastruttura di download.

L'installer compromesso estrae un archivio protetto da password denominato `gadget.7z`, contenente un ambiente Python 3.9 incorporato, che viene utilizzato per eseguire moduli malevoli. Durante l'installazione vengono inoltre create attività pianificate nascoste, tra cui DefualtAutoUpdateForWindows (con errore ortografico intenzionale) e, in alcuni casi, GoogleCacheClearServices, finalizzate ad assicurare la persistenza del malware mediante esecuzioni periodiche.

Poiché il software compromesso veniva distribuito attraverso il canale ufficiale di download del vendor, il pacchetto malevolo poteva risultare particolarmente difficile da distinguere da quello legittimo, eludendo i controlli basati sull'affidabilità della sorgente e inducendo gli utenti a considerarlo attendibile.

## Prodotti e/o versioni affette

NoMachine Personal Edition for Windows

- pacchetto `nomachine-personal-edition_10.2.3_1_x64.exe` scaricato tra il 19 novembre 2026 alle ore 13:43 UTC e il 20 novembre 2026 alle ore 10:00 UTC;
- installer con checksum MD5: `1cea2c6df15a9105faf45ae29ce530bd`

## Azioni di mitigazione

In linea con le dichiarazioni del vendor, si raccomanda di:

- identificare eventuali download del pacchetto `nomachine-personal-edition_10.2.3_1_x64.exe` effettuati nell'intervallo temporale indicato dal vendor;
- non installare il pacchetto sospetto e cancellarlo immediatamente qualora sia stato solamente scaricato;
- verificare l'hash MD5 dei file conservati localmente e confrontarlo con i valori pubblicati nell'avviso di sicurezza;
- verificare la presenza delle attività pianificate DefualtAutoUpdateForWindows e GoogleCacheClearServices;
- verificare la presenza del processo `pythonw.exe` e della directory C:\Program Files\NoMachine\python;
- verificare la presenza dei file `gadget.7z`, `7zr.exe` e gli altri componenti riconducibili all'infezione;
- eseguire una scansione completa mediante software antivirus aggiornato.

Qualora il software malevolo sia stato installato, si raccomanda inoltre di:

- isolare dalla rete i sistemi compromessi;
- eseguire una reinstallazione completa del sistema operativo utilizzando supporti di installazione affidabili;
- ripristinare esclusivamente i dati personali necessari da copie preventivamente verificate;
- modificare le credenziali potenzialmente esposte utilizzando un dispositivo considerato affidabile;
- abilitare l'autenticazione a due fattori sugli account interessati, ove disponibile;
- monitorare eventuali attività anomale sugli account personali e aziendali utilizzati sul sistema compromesso.

Infine, si raccomanda di valutare l’implementazione, sui propri apparati di sicurezza, degli Indicatori di Compromissione (IoC)[<sup>\[1\]</sup>](https://www.acn.gov.it/portale/w/supply-chain-attack-installer-malevolo-di-nomachine-personal-edition-per-windows-distribuito-attraverso-il-server-ufficiale-di-download#fn-1) disponibili all’interno del bollettino di sicurezza riportato nella sezione Riferimenti.

[\[1\]](https://www.acn.gov.it/portale/w/supply-chain-attack-installer-malevolo-di-nomachine-personal-edition-per-windows-distribuito-attraverso-il-server-ufficiale-di-download#fnref-1) *Per definizione, non tutti gli indicatori di compromissione sono malevoli. Questo CSIRT non ha alcuna responsabilità per l'attuazione di eventuali azioni proattive (es. inserimento degli IoC in blocklist) relative agli indicatori forniti. Le informazioni contenute in questo documento rappresentano la migliore comprensione della minaccia al momento del rilascio.*

| Titolo della tabella |  |  | 
|---|---|---|
| Versione | Note | Data | 
|---|---|---|
| 1.0 | Pubblicato il 24-11-2026 | 24/11/2026 | 

## Criticità

Alto (70.0)

## Argomenti

## Data pubblicazione

24/11/26 ore 12:16

## Data Ultimo Aggiornamento

24/11/26 ore 12:16
