# Shared Minecraft MCP Control Ownership

Use this workflow when multiple agents can control the same Minecraft client through the Minecraft MCP service. Follow the service protocol exactly; do not invent extra operations, parameters, token fields, or Mod-side calls. If the control tools are not exposed in the current session, do not send game-control actions.

## Acquire And Use Control

1. Call the server operation `acquire_control({agentName, waitTimeoutMs})` once before the task's first game-changing action. The server grants ownership through a FIFO queue. `waitTimeoutMs: 0` fails immediately when busy; the default is 300,000 ms and the maximum is 300,000 ms.
2. When the queued request reaches the front, the server generates a random control token and calls the Mod operation `acquire_control({agentName, controlToken})`. Use the current token made available by the exposed server protocol; follow its documented response schema and do not infer a field name or obtain a token from unrelated state. Do not call the Mod-side operation directly.
3. Include the current token as a top-level field on every write/control action, in the exact way required by that action's exposed schema. Read-only state and screenshot queries do not need a token. Do not act if acquisition times out or fails.
4. For a task segment that needs rapid local control, start `laya_control_loop_start` with the current token. Retain its `sessionId`; use `laya_control_loop_status` or `laya_control_loop_wait` to monitor it, and `laya_control_loop_stop` to stop it. These session operations require the same active lease token and session ID. Allow at most one running local session per lease, and start another only after the previous session is terminal. While it runs, do not send overlapping game-changing actions from the high-level agent; use the session status/wait/stop operations until the loop exits or is stopped.
5. The default idle timeout is disabled so the task owner keeps control while it reasons, waits for Laya, or checks observations. A deployment may set a positive idle timeout; in that case, use `keep_control_alive(controlToken)` while retaining ownership and never use an expired token. Successful control actions, session steps, and keepalive calls refresh that optional timeout.
6. Keep the same lease for the whole user task. Do not release or reacquire between actions, during Laya inference, a running local session, or while the agent is thinking. If relinquishing control to another agent, release it first. The server owns FIFO queueing; do not build or assume a separate Mod-side queue.

## Release And Disconnect

- Put the entire task's control work in one `try/finally` and call `release_control({controlToken})` when the task succeeds, fails, is cancelled, or hands control to another agent. Do not release during intermediate reasoning or observations. If acquisition failed and no token was issued, there is no lease to release.
- Releasing the lease, stopping the session, Mod disconnection, or MCP shutdown must cancel its background Laya loop and clear held input; inspect the terminal trace before deciding whether the task itself succeeded. A model-reported `objective_complete` still requires high-level verification against the user's success condition.
- Every loop terminal path attempts `stop_all_input`. If a `laya_control_loop_start` request is cancelled after creating its session, the MCP cancels that new session and waits for cleanup; cancelling only a `laya_control_loop_wait` request cancels the waiter, not the background loop.
- If an explicitly configured idle lease expires, the server invokes Mod-side release and advances the FIFO queue; treat the old token as invalid. Release paths must clear the departing owner's active inputs before another agent controls the client.
- If the MCP stdio or WebSocket session ends, or the Mod connection drops, the service immediately releases ownership and clears all active inputs. After reconnecting, discard the old token and acquire a new lease before any write action.
- When implementing or modifying the MCP Mod, ensure lease expiry and all disconnect paths clear ownership and held input, and show the current owning `agentName` in a top-left indicator. Update or clear stale ownership display when the owner changes or releases control.

Minecraft MCP owns game state and in-game actions. IDEA MCP remains limited to exposed IDE, build, log, and debugger operations; IDE access does not acquire Minecraft control or bypass this protocol.
