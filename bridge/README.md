# Bridge Protocol (Fallback)

If `sessions_send` cannot find target session labels, use file handoff:

- Bob writes requests to: `/root/.openclaw/workspace/bridge/bob_to_nova.md`
- Nova writes responses to: `/root/.openclaw/workspace/bridge/nova_to_bob.md`

Required fields per handoff:
- timestamp
- task
- required files/paths
- status

Preferred path remains `sessions_send(sessionKey=...)`.
