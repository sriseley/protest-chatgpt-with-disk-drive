#!/bin/bash

FIREFOX_APPDIR="$HOME/.mozilla/firefox"
INSTALLS_FILE="$FIREFOX_APPDIR/installs.ini"
PROFILE_FOLDER=$(grep -o '[A-Za-z0-9]*\.[A-Za-z0-9-]*' $INSTALLS_FILE)
PLACES_DB="$FIREFOX_APPDIR/$PROFILE_FOLDER/places.sqlite"

python db-scanner.py $PLACES_DB

[ $? -eq 0 ] && eject
