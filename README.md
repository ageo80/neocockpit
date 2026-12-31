<p align="center"><img src="docs/images/neocockpit/home.png" width="100%" alt="NeoCockpit su uno schermo da 10 pollici: orologio e meteo a sinistra, quattro contagiri, schede con angoli illuminati"></p>

<h1 align="center">NeoCockpit</h1>
<p align="center"><b>Pannelli touch ESP32 per Home Assistant, con l'aspetto del quadro strumenti di un'auto.</b></p>

NeoCockpit è un restyling di [Tessera](https://github.com/MaxGramser/homeassistant_espscreen) di Max Gramser (versione
0.4.139). Funzioni, schermi supportati e configurazione sono quelli di Tessera; cambiano l'aspetto, il carattere e il
nome. Non è un prodotto di Tessera e il suo autore non ne dà assistenza.

| 4 pollici, notte | 4 pollici, notte | 4 pollici, giorno |
| --- | --- | --- |
| ![Contagiri](docs/images/neocockpit/console.png) | ![Schede](docs/images/neocockpit/tiles.png) | ![Look diurno](docs/images/neocockpit/tiles-light.png) |

## Cosa cambia

- **Contagiri.** Gli anelli sono a segmenti, con una scala interna che si accende fino al valore.
- **Barre a LED** per luminosità, volume e posizione.
- **Angoli illuminati** su ogni scheda, nel colore dello stato.
- **Colori neon** per gli stati di Home Assistant, su fondo blu-nero; il look diurno è in alluminio chiaro.
- **Carattere proprio**, ricavato da Exo 2 e Oxanium.
- **Modalità scura attiva** su uno schermo nuovo.
- **Editor web** con la stessa grafica, chiaro e scuro.

## Installazione

> Il repository deve essere **pubblico**: Home Assistant e gli schermi scaricano da qui l'app, i componenti e i caratteri.

1. In Home Assistant: **Impostazioni → App → Store → Repository**, aggiungi `https://github.com/ageo80/neocockpit`.
2. Installa **NeoCockpit Screen Manager** e aprilo.
3. Collega lo schermo via USB e segui **New screen**.

Il firmware già pronto non c'è ancora: la prima volta viene compilato. Per averlo, avvia a mano il workflow
**Prebuilt firmware** nella scheda Actions.

Per gli schermi già collegati a Tessera serve una nuova installazione: puntano al repository originale.

## Modificare la grafica

| Cosa | File |
| --- | --- |
| Colori, giorno e notte, e neon degli stati | `components/smart_display/theme.h` |
| Angoli delle schede | `hud_frame` in `components/smart_display/tile_widgets_lvgl.h` |
| Contagiri | `segments` e `scale` in `components/smart_display/meter_paint.h` |
| Barre a LED | `lamps` in `components/smart_display/kit.cpp` |
| Raggio degli angoli | `TILE_RADIUS` in `packages/looks/` |
| Carattere | `tools/make_fonts.py` |
| Editor | `web/src/styles/tokens.css` e `cockpit.css` |

La documentazione tecnica è quella di Tessera, in [docs/](docs/README.md); il README originale è
[qui](docs/TESSERA_README.md). Descrizioni e immagini in quelle pagine possono mostrare ancora la grafica originale.

## Licenza e crediti

[GNU AGPL v3](LICENSE), come Tessera: chi distribuisce NeoCockpit, o una sua modifica, deve pubblicarne il codice. L'autore
di Tessera chiede inoltre di non venderla come prodotto senza accordarsi con lui. I crediti completi sono in
[NOTICE](NOTICE). Se il progetto ti è utile, [sostieni Max Gramser](https://github.com/sponsors/MaxGramser).

---

<sub>For developers: NeoCockpit builds with its own **ESPHome 2026.11.1**; it also builds in your own ESPHome Device Builder
with ESPHome 2026.11 (2026.11.1 or a later 2026.11 release).</sub>
