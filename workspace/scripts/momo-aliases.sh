# Source from your ~/.zshrc or ~/.bashrc on the agent host (lynnhu@10.6.76.35).

alias momo-status='nemohermes momo status'
alias momo-logs='nemohermes momo logs --follow'
alias momo-connect='nemohermes momo connect'
alias momo-cron='docker exec $(docker ps -q --filter name=openshell-momo | head -1) hermes cron list'
alias momo-cron-status='docker exec $(docker ps -q --filter name=openshell-momo | head -1) hermes cron status'
alias momo-mem='docker exec $(docker ps -q --filter name=openshell-momo | head -1) ls -lt /sandbox/.hermes/memories/'
