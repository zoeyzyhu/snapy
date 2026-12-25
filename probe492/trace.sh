#!/bin/bash
# trace.sh LABEL PROGRAM ARGS...: one launch with the options on the branch, ranks timed
export STAMPS=$PWD/stamps.txt T0; label=$1; shift; : > "$STAMPS"
T0=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
torchrun --standalone --local-addr=localhost --no-python --nproc-per-node=2 "$(dirname "$0")/stamp.sh" "$@" > trace.out 2>&1; rc=$?
e=$(perl -MTime::HiRes=time -e 'printf "%.3f", time')
echo "== $label: launch $(echo "$e - $T0" | bc) s, exit $rc"; cat "$STAMPS"
grep -c "Unable to find address for: snapy_no_such_interface" trace.out || true
