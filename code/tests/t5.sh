#!/bin/bash
# quick variants of the tunnel in the feed's framing
cd /home/claude/work/v6; timeout 280 node t2.mjs "$@" 2>&1 | grep -v "agent-proxy\|gvt1\|llowed\|per-tool" | cut -c1-900
