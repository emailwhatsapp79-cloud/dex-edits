#!/bin/bash
# Push commits one at a time (the line drops) until every given videos/ file is really online with the right size.
# usage: push_wait.sh file1 [file2 ...]   (git can print "up to date" after a dropped connection, so check the URL, not git)
cd "$(dirname "$0")/.."; U=https://raw.githubusercontent.com/emailwhatsapp79-cloud/dex-edits/main
git config http.postBuffer 157286400
on(){ [ "$(curl -sI --max-time 20 "$U/$1" | grep -i '^content-length' | tr -dc 0-9)" = "$(stat -c %s "$1")" ]; }
for t in $(seq 1 40); do
  timeout 30 git fetch -q 2>/dev/null
  for c in $(git rev-list --reverse origin/main..HEAD); do timeout 600 git push -q origin $c:main 2>/dev/null || break; done
  ok=1; for f in "$@"; do on "$f" || ok=0; done
  [ $ok = 1 ] && { echo "ONLINE: $*"; exit 0; }; sleep 12
done; echo "NOT ONLINE after 40 tries"; exit 1
