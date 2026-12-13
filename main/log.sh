#!/system/bin/sh
/system/bin/logcat -s Unity | grep --line-buffered -iE "master|event 25[45]|actor"
# is ran by a head.py sub
