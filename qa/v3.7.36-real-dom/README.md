# v3.7.36 — QA pubblico dei modelli PHP reali

Questo ramo contiene esclusivamente i 196 frammenti HTML statici acquisiti dal ROOT sanificato v3.7.35: HERO/breadcrumb, intestazione della sezione e guida editoriale. Non contiene sorgenti PHP, credenziali, configurazioni, offerte, prezzi, dati di prodotto o snapshot database.

Il workflow costruisce il renderer Next.js 16.5.1 e confronta i 196 frammenti generati con i riferimenti PHP reali tramite token DOM normalizzati. Il bundle è destinato a essere importato nel repository privato di produzione solo dopo esito positivo.

Fingerprint dei sorgenti PHP v3.7.36 già integrati nella build privata: \`2e8a24bc45e3d9893fa0662e1e3e7bdf2b3cb2ab210bef70570d1817d1d73761\`.
