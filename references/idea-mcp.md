# IDEA MCP For Mod Development And Debugging

Use this reference when a Java/Gradle Minecraft Mod task can benefit from operating the project through an IDEA MCP exposed in the current session.

## Discover Existing Capabilities

- Treat IDEA MCP as an already implemented external IDE bridge. Do not create or modify an MCP server, connector, plugin, adapter, or replacement to provide IDEA access.
- Inspect the currently callable tools and read their descriptions and schemas before invoking them. Confirm which project and IDE instance they target. Use project configuration or documentation only to identify an existing connection; configuration by itself does not prove that an MCP tool is available in this session.
- Invoke an operation only when the exposed tool documentation describes that operation and its required inputs. Do not infer a tool name, argument shape, or support for IDE, build, log, run, or debugger operations.
- If no IDEA MCP operation is exposed, state that IDE control is unavailable in this session. Continue with permitted local Gradle and static checks when they satisfy the task. Do not implement a bridge, invent a connection, or ask the user to configure a nonexistent tool.

## Supported Development Uses

For a Java/Gradle Mod project, use documented, exposed IDEA MCP operations when they fit the requested work, for example to inspect project files and IDE diagnostics, run a documented IDE build action, inspect build/run output and logs, or operate a debug session. Keep Gradle command execution subject to `SKILL.md`: use the system-installed `gradle` command for Gradle tasks and never invoke `gradlew`, `gradlew.bat`, or another Gradle Wrapper entry point.

Use debugger capabilities only when the current tool documentation confirms them. Depending on what is actually exposed, this may include adding or removing breakpoints, starting or attaching a debug session, resuming execution, stepping over/into/out, selecting a stack frame, reading the call stack and local variables, or evaluating an expression. These are capability examples, not assumed tool operations. Never claim an unsupported debugger action succeeded.

## Verify IDE Actions With IDE Evidence

1. Before an IDE or debugger operation, confirm the target project, run/debug configuration, and documented operation. Check that the action is within the user's requested scope.
2. After a build, read the resulting build status and relevant output or logs. A successful tool response alone is not proof that compilation or the requested build completed.
3. After changing a breakpoint, read back the IDE state when supported and confirm the requested breakpoint location and enabled state. After starting, resuming, or stepping a debug session, inspect the resulting execution state. For a breakpoint task, verify the paused location and selected thread/frame before relying on the stack or locals; identify the frame and scope for reported values.
4. Base conclusions on the observed IDE/build/debug output. Distinguish missing, stale, or inaccessible evidence from a verified success. Do not claim that a build, breakpoint, or game behavior was verified when the corresponding evidence was not returned.

IDEA MCP evidence can establish project, build, log, and debugger state. It does not by itself establish Minecraft gameplay state or visual results. Use Minecraft MCP only for its exposed game-state, screenshot, and in-game control operations, and keep client launching or testing within the authorization and verification boundaries in `SKILL.md`. When agents share a client, any Minecraft MCP write must follow [minecraft-mcp-control.md](minecraft-mcp-control.md); IDEA debugger access does not acquire that control lease.
