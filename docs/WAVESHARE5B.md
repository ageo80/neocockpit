# Waveshare ESP32-S3-Touch-LCD-5B, 1024 x 600

The board of the Waveshare 5-inch ([WAVESHARE5.md](WAVESHARE5.md)) with sharper glass: the same RGB pins, GT911 touch and
CH422G expander, an ESP32-S3 with 16 MB flash and 8 MB of octal PSRAM. **Experimental**: made from the maker's data and
rendered on a computer, not yet accepted on the glass.

## Install

Choose **Waveshare · 5 inch** (ESP32-S3-Touch-LCD-5B) in **New screen** and follow [Easy setup](EASY_SETUP.md). The package is
`packages/waveshare5b.yaml`, the checkout entry `checkout/waveshare5b.yaml`.

## Layout and capabilities

- Lying down: three columns of three cells. Standing up: one column of five.
- The standard look at 237 dpi, so a tile keeps its size in millimetres.
- The backlight is lit or dark and stays lit (`features/backlight-always-on.yaml`): no brightness, standby or night.

## The panel's timings

21 MHz with the porches of Espressif's ESP32_Display_Panel for this board, 24 pictures a second. ESPHome's model
`WAVESHARE-5-1024X600` runs at 16 MHz, 18 a second. If the picture jumps or slips sideways, the PSRAM cannot keep up:
set `pclk_frequency: 16MHz` for `my_display` in the screen's Override YAML.

## To check on the glass

The colours, touch in the four corners, a page switch without a shifted picture, and `heap_free` above 40 KB under a full
layout.
