# DF-Project-QA — DealFinder Automated Testing & Quality Assurance

Baseline operativa accettata: **v3.7.46**, 22 dicembre 2026. I checkpoint e le suite v3.7.31–.33 qui sotto sono evidenze storiche. Nessun deploy automatico. I collaudi usano dati sintetici e repository isolati; il laboratorio HTML esteso è cifrato, i log riservati sono conservati solo cifrati. Non pubblicare credenziali, chiavi o backup live.

## Collaudi verificati

| Suite | Run | Esito |
|---|---|---|
| v3.7.31 MySQL matrix | [49743106987](https://github.com/staffyouandus-creator/DF-Project-QA/actions/runs/49743106987) | 80/80 |
| v3.7.31 HTML | [49744981207](https://github.com/staffyouandus-creator/DF-Project-QA/actions/runs/49744981207) | 23/23 |
| v3.7.32 Next export dimostrativo | [49746658498](https://github.com/staffyouandus-creator/DF-Project-QA/actions/runs/49746658498) | 22 contratto + 4 Chromium |
| v3.7.32 griglia categorie | [49747993001](https://github.com/staffyouandus-creator/DF-Project-QA/actions/runs/49747993001) | 7/7 lingue, 56 card |
| v3.7.33 discovery DOM | [49750263880](https://github.com/staffyouandus-creator/DF-Project-QA/actions/runs/49750263880) | 28/28 Chromium |

[Checkpoint e roadmap congelata](https://github.com/staffyouandus-creator/DF-Project-Root/blob/work/v3.7.33-next/checkpoints/v3.7.33/README.md).

Il replatform è stato successivamente consolidato. Per lo stato corrente e i prossimi gate consultare la [roadmap canonica](https://github.com/staffyouandus-creator/DF-Project-Root/blob/main/docs/project/ROADMAP.md). I test su fixture non certificano la totalità dei percorsi di produzione. Non riaprire i collaudi già conclusi senza regressioni.

## Riferimento corrente

[DF-Project-Root](https://github.com/staffyouandus-creator/DF-Project-Root) è la repository canonica. [Protocollo permanente](https://github.com/staffyouandus-creator/DF-Project-Root/blob/main/docs/project/PROTOCOLLO-AGGIORNAMENTI.md) e [registro aggiornamenti](https://github.com/staffyouandus-creator/DF-Project-Root/blob/main/CHANGELOG.md) si applicano anche ai collaudi. QA pubblica, fixture sintetiche, nessun deploy.
