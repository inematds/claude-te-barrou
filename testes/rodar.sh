#!/usr/bin/env bash
# Roda os três arquivos de teste ao mesmo tempo. Sai com erro se algum falhar.
cd "$(dirname "$0")" || exit 1
pids=(); for t in teste_*.py; do python3 -B "$t" & pids+=($!); done
rc=0; for p in "${pids[@]}"; do wait "$p" || rc=1; done; exit $rc
