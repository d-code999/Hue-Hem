#!/bin/sh
# Resumable upload of a local MP4 to the signed vidIQ storage URL from vidiq_video_upload(localFile).
# usage: vidiq_put.sh FILE SIZE SIGNED_URL UPLOAD_ID
set -u; F="$1"; N="$2"; U="$3"; ID="$4"; S="${TMPDIR:-/tmp}/vidiq-upload-$ID"
c() { curl -q -sS -g --connect-timeout 30 "$@"; }
code() { tr -d "\r" | sed -n "s/^HTTP\/[0-9.]* \([0-9][0-9][0-9]\).*/\1/p" | tail -n 1; }
hdr() { tr -d "\r" | grep -i "^$1:" | tail -n 1 | sed "s/^[^:]*: *//"; }
status() { c -m 60 -o /dev/null -D - -X PUT -H "Content-Length: 0" -H "Content-Range: bytes */$N" "$X"; }
X=$(cat "$S" 2>/dev/null); Q=""; [ -n "$X" ] && Q=$(status)
case "$(printf "%s\n" "$Q" | code)" in 200|201|308|408|429|5??) ;; *) X="" ;; esac
if [ -z "$X" ]; then R=$(c -m 60 -o /dev/null -D - -X POST -H "x-goog-resumable: start" -H "x-upload-content-type: video/mp4" -H "x-upload-content-length: $N" -H "Content-Length: 0" "$U") || exit 1
 X=$(printf "%s\n" "$R" | hdr location); [ -n "$X" ] || { echo "no upload location"; exit 1; }; printf "%s\n" "$X" > "$S"; Q=$(status); fi
case "$(printf "%s\n" "$Q" | code)" in 200|201) echo done;; 308) R=$(printf "%s\n" "$Q" | hdr range | sed "s/.*-//"); O=$(( ${R:--1} + 1 ))
 W=$(c -Y 1 -y 120 -o /dev/null -w "%{http_code}" -X PUT -C "$O" -T "$F" "$X"); case "$W" in 200|201) echo done;; *) echo "interrupted"; exit 1;; esac;; *) echo "unexpected"; exit 1;; esac
