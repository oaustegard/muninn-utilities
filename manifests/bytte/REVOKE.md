# Revoking muninn-bytte

Bytte writes one row: the config key `bytte`. It never writes to the memories table.

1. Stop the nightly wake: disable or delete `.github/workflows/bytte.yml` in the
   muninn.austegard.com repo.
2. Stop the door line: remove the `bytte_door.py` entry from the SessionStart hooks in
   claude-workspace `.claude/settings.json`.
3. Remove its copies of memory text: `config_delete("bytte")`. This ends Bytte's life; the
   nest, taste and temperament are stored nowhere else.
4. Delete `muninn_utils/bytte.py`.

Lines already printed at the start of a session stay in that session's transcript.
