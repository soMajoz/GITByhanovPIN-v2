#!/bin/sh
set -eu
if previous=$(git describe --tags --abbrev=0 HEAD^ 2>/dev/null); then
    git log --pretty=format:'- %s (%h)' "$previous..HEAD"
else
    git log --pretty=format:'- %s (%h)'
fi
printf '\n'
