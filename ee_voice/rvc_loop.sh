end=$((SECONDS+$1))
while [ $((SECONDS+60)) -lt $end ]; do
  before=$(ls /home/claude/tts/e01v/rvc | wc -l)
  python3 /home/claude/tts/e01v/gen_rvc.py 400 > /dev/null 2>&1
  after=$(ls /home/claude/tts/e01v/rvc | wc -l)
  [ "$after" -eq "$(ls /home/claude/tts/e01v/cb | wc -l)" ] && break
  [ "$after" -eq "$before" ] && { echo stuck; break; }
done
echo rvc $(ls /home/claude/tts/e01v/rvc | wc -l) cb $(ls /home/claude/tts/e01v/cb | wc -l)
