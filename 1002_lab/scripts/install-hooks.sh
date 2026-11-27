#!/bin/sh
set -eu
root=$(git rev-parse --show-toplevel)
if [ -d "$root/0502_lab/.githooks" ]; then
    chmod +x "$root/0502_lab/.githooks/"*
    git config --local core.hooksPath "$root/0502_lab/.githooks"
else
    chmod +x "$root/.githooks/"*
    git config --local core.hooksPath "$root/.githooks"
fi
echo "Git hooks installed"
