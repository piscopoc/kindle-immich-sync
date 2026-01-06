# Kindle Immich Picture Frame
The idea is to turn a Kindle Paperwhite into an eInk digital picture frame displaying photos from an Immich album.

Every 24h a new photo will be displayed. In the top left the battery percentage is displayed.

![screenshot](./screenshot.jpg)

## What's What

* `get_immich.py`: Downloads a random image from an Immich album.
* `kindle-immich.sh`: Main loop on kindle, handles kindle stuff, wifi, calls `get_immich.py`, suspend to RAM etc.
* `wifi.sh`: Wifi helper script
* `sync2kindle.sh`: Simple rsync helper for development

## Kindle preparation:
* Get a Kindle Paperwhite 2 or 3 (other models may also work with modifications to this code)
* jailbreak the kindle (doh!)  --> [Mobileread Forum Thread](https://www.mobileread.com/forums/showthread.php?t=320564)
* Install KUAL and MRPI (MRPI includes fbink)
* Add USBnetworking and python (via MRPI)

## Setup
* Immich: Create an album in Immich and add a couple of photos. I typically use black and white filtered copies of photos. The "Vista" Filter in Google Photos works fine for me for enhancing contrast. Also, I use the "Light" fader to slightly overexpose the photos. This makes them more suitable for using a 4-bit eInk display. Just using the original color images looked too dull on the eink display.

* Immich API Key: You will need an API Key from your Immich instance. Go to your Account Settings -> API Keys and create a new one.

* Configuration: Copy `immich.json.example` to `immich.json` and edit it to include your Immich URL (e.g. `https://your-immich.com/api`), your API Key, and the name of the album you want to display.

* Edit `wifi.sh`, add SSID and PW for your wifi.

* Edit `FBROTATE`and  `BACKLIGHT` in `kindle-immich.sh` according to your hardware.

## Credits
Originally based on code for Google Photos by mattzz.
