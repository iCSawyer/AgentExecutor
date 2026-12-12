#!/usr/bin/env bash

ts_utc() { printf '%s.%s UTC' "$(date -u '+%Y-%m-%d %H:%M:%S')" "$(date -u '+%N' | cut -c1-6)"; }

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
source "$script_dir/final_all_datasets_need_to_run.sh"

log_dir="/workspace/Evaluation/logs"
mkdir -p "$log_dir"
timestamp="$(date -u '+%Y%m%d-%H%M%S').$(date -u '+%N' | cut -c1-6)"
log_file="$log_dir/open-source_all-$timestamp.log"
exec > >(tee -a "$log_file") 2>&1

agent_type="default"

for id in "${open_source_all[@]}"; do
    project="${id%%_*}"
    idx="${id##*_}"
    start_time=$(date +%s)
    echo "================================="
    echo "START dataset=open-source project=$project idx=$idx started_at=$(ts_utc)"
    echo "================================="
    python -m lge.run_evaluation \
        --phase "cov" \
        --dataset "open-source" \
        --project "$project" \
        --idx "$idx" \
        --agent_type "$agent_type" \
        --output_directory "/workspace/Evaluation/outputs/" \
        --evaluation_directory "/workspace/Evaluation/main_directory/"
    status=$?
    duration_seconds=$(( $(date +%s) - start_time ))
    echo "================================="
    echo "END dataset=open-source project=$project idx=$idx ended_at=$(ts_utc) duration_seconds=$duration_seconds exit_code=$status"
    echo "================================="
done
