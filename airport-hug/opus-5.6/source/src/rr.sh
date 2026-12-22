#!/bin/bash
# rr.sh EST LABEL script args... : run a Blender script through the shared queue, quietly
est=$1; lab=$2; shift 2
kit/render --est $est --label $lab -- -P "$@" 2>&1 | grep -E "RENDER|rror|Trace|File \"|exit [1-9]|started after" | cut -c1-240 | tail -${RR_TAIL:-25}
