# QA del sottoinsieme pubblico 3.7.46

Questo non è il sito installabile, né il test integrale della versione in produzione.
Il test pubblico verifica soltanto i 128 file originali autorizzati, il manifest e l'attribuzione richiesta. Non acquisisce né contiene credenziali, dati utente, dati commerciali, backend privato, schemi reali o cache. Per i test di rilascio reali usare l'ambiente privato separato.

## Avvio
Linux, Python 3.10+, Node e PHP CLI. Passare la cartella specifica del sottoinsieme pubblico (131 file), non il checkout privato completo.

```sh
bash run.sh /path/to/public-source/v3.7.46
```

Per CI, collocare questi file sotto `qa/public-subset-v3.7.46/`, tranne il workflow che va nella root `.github/workflows/`. Il file `canonical-commit.txt` contiene lo SHA completo e verificato del commit pubblico canonico. Il workflow rifiuta segnaposti e riferimenti variabili. Usa soltanto fetch Git dei due commit immutabili, senza token, e poi disabilita la rete nel namespace dei test. Non usa Actions esterne, package manager, scheduler o chiamate live. Nessun artifact o log privato viene caricato. In CI PHP è la versione preinstallata sul runner dichiarato nel log; non va confusa con una matrice PHP 8.0/8.4 privata.

## Copertura
- SHA-256 e byte count 128/128, licenza AccountIcons, insieme 131 file e manifest doppio.
- XML/sicurezza strutturale SVG 57, JSON webmanifest 2, riferimenti CSS 25; 16 risorse assenti intenzionalmente (elenco controllato), 0 URL CSS esterni letterali. Non riproduce il rendering esatto.
- Sintassi dei 12 JavaScript, 18 PHP.
- Nove test PHP puri su misure, dizionari, icone e fallback. Nessun CategoryLocale (non autorizzato).
- Diciotto test dei moduli localizzazione JS originali in DOM sintetico, sette lingue, fallback, evento e zero rete; nessun browser reale, layout, API o endpoint.
- Il runner temporaneo legge ed esegue soltanto il sottoinsieme approvato. Un manifest divergente o una nuova dipendenza CSS ignota fa fallire la verifica.

La suite non certifica login, autorizzazioni, MySQL, limiti API, cache commerciale, LKI, retention, deploy, percorsi/SEO verso il sito reale o regresso UI visivo. Tali verifiche richiedono i sorgenti completi e fixture private.
