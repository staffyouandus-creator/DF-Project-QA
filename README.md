# DealFinder Automated Testing & Quality Assurance

Baseline operativa accettata: **v3.7.33**, 16 dicembre 2026. Nessun deploy automatico. I collaudi usano dati sintetici e repository isolati; il laboratorio HTML esteso è cifrato, i log riservati sono conservati solo cifrati. Non pubblicare credenziali, chiavi o backup live.

## Collaudi verificati

| Suite | Run | Esito |
|---|---|---|
| v3.7.31 MySQL matrix | [49743106987](https://github.com/staffyouandus-creator/dealfinder-qa/actions/runs/49743106987) | 80/80 |
| v3.7.31 HTML | [49744981207](https://github.com/staffyouandus-creator/dealfinder-qa/actions/runs/49744981207) | 23/23 |
| v3.7.32 Next export dimostrativo | [49746658498](https://github.com/staffyouandus-creator/dealfinder-qa/actions/runs/49746658498) | 22 contratto + 4 Chromium |
| v3.7.32 griglia categorie | [49747993001](https://github.com/staffyouandus-creator/dealfinder-qa/actions/runs/49747993001) | 7/7 lingue, 56 card |
| v3.7.33 discovery DOM | [49750263880](https://github.com/staffyouandus-creator/dealfinder-qa/actions/runs/49750263880) | 28/28 Chromium |

[Checkpoint e roadmap congelata](https://github.com/staffyouandus-creator/dealfinder-next/blob/work/v3.7.33-next/checkpoints/v3.7.33/README.md).

Prossimo obiettivo: collaudare un percorso Next.js effettivo a parità grafica. I test su fixture non certificano la totalità dei percorsi di produzione. Non riaprire i collaudi già conclusi senza regressioni.
