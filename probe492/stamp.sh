#!/bin/bash
# stamp.sh PROGRAM ARGS...: run one rank and record how long it ran
trap : TERM
now() { perl -MTime::HiRes=time -e 'printf "%.3f", time'; }
s=$(now); "$@"; rc=$?; e=$(now)
echo "rank ${RANK} addr=${MASTER_ADDR} started +$(echo "$s - $T0" | bc) s, ran $(echo "$e - $s" | bc) s, exit $rc" >> "$STAMPS"
exit $rc
