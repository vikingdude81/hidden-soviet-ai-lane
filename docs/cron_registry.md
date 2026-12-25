# cron registry — hidden-soviet-ai-lane

Watch: new Zenodo deposits by creator "Manokhin, Valery" (also polls record 25420505 for version bumps).
- Script: ~/AppData/Local/hermes/scripts/hsa-watch.sh
- State: ~/AppData/Local/hermes/state/hsa_seen.json
- Query (skill recipe, quoted creator full-text): https://zenodo.org/api/records?q=%22Manokhin%2C%20Valery%22&size=25
- no_agent; prints only on new ids; baseline seeded at registration 2026-12-24.
- Retire condition: 12 months with no new deposits, or claimant exits public record.
