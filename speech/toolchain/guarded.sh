# Memory guard for model jobs on the 16GB MacBook (source this file).
# usage: mem_wait [required_free_percent]  -> blocks until enough free memory
# defaults to 40%; pass 70 for Higgs-4B-class jobs (9GB model + overhead)
mem_wait() {
	local need="${1:-40}"
	while true; do
		pct=$(memory_pressure -Q | grep -o '[0-9]*' | tail -1)
		if [ -n "$pct" ] && [ "$pct" -ge "$need" ]; then echo "mem free: ${pct}% (need ${need}%)"; return 0; fi
		echo "mem low (${pct:-?}%) — need ${need}% — waiting 20s"; sleep 20
	done
}
