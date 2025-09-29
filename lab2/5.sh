#!/bin/bash

ps -eo user,comm \
| awk ' NR>1 && tolower($2) ~ /^python/ {print $1}'\
| sort -u | wc -l

