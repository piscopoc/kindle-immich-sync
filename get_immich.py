#!/usr/bin/env python3
# coding: utf8

import requests
import json
import logging
import os
import sys

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
log = logging.getLogger(__name__)

CONFIG_FILE = 'immich.json'

def load_config():
    if not os.path.exists(CONFIG_FILE):
        log.error(f"Config file {CONFIG_FILE} not found. Please copy immich.json.example to {CONFIG_FILE} and configure it.")
        sys.exit(1)

    with open(CONFIG_FILE, 'r') as f:
        return json.load(f)

def get_album_id(base_url, api_key, album_name):
    headers = {
        'Accept': 'application/json',
        'x-api-key': api_key
    }

    url = f"{base_url}/albums"
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        albums = response.json()

        for album in albums:
            # Check likely keys for album name
            current_name = album.get('albumName') or album.get('name') or album.get('title')
            if current_name == album_name:
                return album.get('id')

        log.warning(f"Album '{album_name}' not found.")
        return None
    except requests.exceptions.RequestException as e:
        log.error(f"Error fetching albums: {e}")
        return None

def main():
    config = load_config()

    base_url = config.get('immich_url', '').rstrip('/')
    api_key = config.get('api_key')
    album_name = config.get('album_name')

    if not base_url or not api_key:
        log.error("immich_url and api_key must be set in config.")
        sys.exit(1)

    album_id = None
    if album_name:
        log.info(f"Looking for album: {album_name}")
        album_id = get_album_id(base_url, api_key, album_name)
        if not album_id:
            log.error(f"Could not find album {album_name}")
            sys.exit(1)

    # Get random asset
    search_url = f"{base_url}/search/random"
    headers = {
        'Accept': 'application/json',
        'x-api-key': api_key
    }

    body = {
        "count": 1,
        "type": "IMAGE"
    }
    if album_id:
        body["albumIds"] = [album_id]

    try:
        log.info("Requesting random asset...")
        response = requests.post(search_url, headers=headers, json=body)
        response.raise_for_status()
        assets = response.json()

        if not assets:
            log.info("No assets found.")
            sys.exit(0)

        asset = assets[0]
        asset_id = asset['id']
        log.info(f"Found asset: {asset.get('originalFileName')} ({asset_id})")

        # Download asset
        # Using 'original' endpoint.
        # Note: If bandwidth is a concern, one might explore other endpoints, but original is safest for now.
        download_url = f"{base_url}/assets/{asset_id}/original"
        log.info(f"Downloading from {download_url}")

        img_response = requests.get(download_url, headers=headers, stream=True)
        img_response.raise_for_status()

        with open('photo.jpg', 'wb') as f:
            for chunk in img_response.iter_content(chunk_size=8192):
                f.write(chunk)

        log.info("Photo downloaded successfully to photo.jpg")

    except requests.exceptions.RequestException as e:
        log.error(f"Error communicating with Immich: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
