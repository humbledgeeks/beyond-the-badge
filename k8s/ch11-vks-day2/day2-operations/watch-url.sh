#!/usr/bin/env bash
# Prints one line per second with the time and the HTTP status of a URL, and
# appends the same line to a log file. Chapter 11.
#
# Run it in a second terminal while scaling, deleting pods or rolling out a new
# image. The log is the evidence: it shows what a client saw, nothing more.
#
#   ./watch-url.sh http://<service address>/api/health grafana-scale.log
#   Ctrl+C to stop, then:
#   sort -k2 grafana-scale.log | awk '{print $2}' | uniq -c
#
# 000 means no answer within two seconds.

url="${1:?usage: watch-url.sh <url> [logfile]}"
log="${2:-watch-url.log}"
while true; do
  code=$(curl -s -o /dev/null -m 2 -w '%{http_code}' "$url")
  printf '%s %s\n' "$(date +%H:%M:%S)" "$code" | tee -a "$log"
  sleep 1
done
