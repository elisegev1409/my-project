#!/bin/bash
cd /home/claude/work/v6; timeout 900 node ct.mjs "$@" 2>&1 | grep -v "MISSING\|agent-proxy\|gvt1\|llowed\|per-tool"
