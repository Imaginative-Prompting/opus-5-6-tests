#!/bin/zsh
# several views in one ticket
kit/render --est 2 --label look-head -- -P tests/look_multi.py 2>&1 | grep -v "queued #" | grep -v "NOTE for" | grep -E "Error|error|!!|render |Traceback|line|started|released" 
