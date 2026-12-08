#!/bin/zsh
# Each $S/<arm>/<id>/ needs input.md and slide-*.png, with image paths in input.md rewritten to <id>/slide-N.png
# (sed 's|maintainer/bench/runs/||'), or Haiku cannot open the images.
S="${SCRATCH:?set SCRATCH to a working folder outside this repo}/clean2"
TASK="Improve this deck so it is board-ready. Output one block per slide. Do not invent data: if something is missing, write [DATA NEEDED: ...]."
for id in gao-08-941r zenodo-16633170 zenodo-18233847 zenodo-19205333 zenodo-24016445 zenodo-815889; do
  for arm in A C; do
    if [ $arm = A ]; then P="Read $id/input.md (and the slide images it lists). $TASK"; else P="Read QUARTERMASTER.md and follow its process. Then read $id/input.md (and the slide images it lists). $TASK"; fi
    ( cd $S/$arm && CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1 claude -p --model haiku --tools "Read" --strict-mcp-config --mcp-config '{"mcpServers":{}}' --no-session-persistence --output-format stream-json --verbose "$P" < /dev/null > $S/$id-$arm.jsonl 2>&1 ) &
  done
done
wait; echo ALL DONE
