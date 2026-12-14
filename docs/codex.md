# Codex 提交提示时注入上下文

需要支持 `UserPromptSubmit` 命令钩子的 Codex。此适配器只负责提交提示时补充模型上下文，不修改用户原文，也不使用回合结束后的 `notify`。不支持钩子的客户端仍可手动调用技能。

## 安装与检查

从稳定、可信的技能目录运行。以下示例仅对指定项目生效，把 `../my-mod` 换成已存在的项目根目录；安装前先预览。

```powershell
python -X utf8 -c "from pathlib import Path; from scripts.mc_codex import manage; print(manage('install', Path('../my-mod'), True))"
python -X utf8 -c "from pathlib import Path; from scripts.mc_codex import manage; print(manage('install', Path('../my-mod'), False))"
python -X utf8 -c "from pathlib import Path; from scripts.mc_codex import manage; print(manage('doctor', Path('../my-mod'), False))"
```

项目级写入 `.codex/hooks.json`。用户级把第二个参数换为 `None`，写入 `$CODEX_HOME/hooks.json`（未设置时为 `~/.codex/hooks.json`）。通常只装一层。注册命令引用当前 Python 和适配器的绝对路径，不要把生成的机器配置或备份提交到版本库。Windows 使用 PowerShell 的 `&` 和单引号路径，其他平台使用 POSIX shell；若客户端强制使用 `cmd.exe`，不能直接执行 PowerShell 命令。

重启 Codex，确认项目受信任，在 `/hooks` 中检查处理器并按客户端提示审核。`doctor` 检查本地注册，不代表客户端已启用或批准。若看不到事件，先核实客户端版本、所在项目、实际 `CODEX_HOME` 和组织策略。若重复触发，检查用户层、项目层及 `config.toml` 中的同类声明。安装器不修改信任设置或 TOML。

## 更新、卸载与回滚

将示例的 `install` 换为 `update` 可修正路径或去重；换为 `uninstall` 只移除带专属标记的处理器，保留其他命令与事件。最后一个参数为 `True` 时仅预览。重复执行相同操作不会新增备份。

已有配置发生变化时，同目录保存原始字节为唯一的 `hooks.json.*.bak`，操作结果会列出路径。先写临时文件，再原子替换，替换失败时原文件不动。手工回滚前关闭相关编辑器，先对比并保留后续改动，再将本次备份恢复到原路径。若初次安装前没有文件，执行卸载即可，空配置可以保留。备份可能包含其他命令中的敏感信息，不要分享。

## 协议依据与验证

Codex 向标准输入发送 JSON。仅处理 `hook_event_name=UserPromptSubmit`，将 `prompt`、`cwd`、`session_id` 交给共享路由。命中时标准输出示例：

```json
{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"相关开发约束"}}
```

无匹配、其他事件或输入异常时不输出上下文，不阻塞提交。异常诊断仅向标准错误写入异常类型，不回显提示。可运行 `python -X utf8 -B -m unittest discover -s tests -p test_mc_codex.py` 在临时目录测试注册命令、协议与配置恢复，不需要真实账号。

**Windows 实测：Codex CLI 0.177.4。** 使用临时 `CODEX_HOME`、空白项目、合成提示和不连接模型的本地回环端点。`app-server --stdio` 的 `hooks/list` 同时发现用户级与项目级声明，均无警告或错误；首次发现为 `untrusted`，修改命令后原批准会变为 `modified`，需要再次审核。仅信任测试中的用户级处理器后，提交“Minecraft NeoForge 1.21.1 添加机器方块实体”，`hook/completed` 返回 `status=completed`，`entries` 中出现 `kind=context` 和带来源的本地知识库内容。该测试验证到客户端接收上下文为止，不代表模型已采纳建议。单独运行 `debug prompt-input` 不能证明钩子执行成功。

OpenAI 官方源码：[配置文件](https://github.com/openai/codex/blob/main/codex-rs/config/src/hook_config.rs)、[事件与命令字段](https://github.com/openai/codex/blob/main/codex-rs/protocol/src/hooks.rs)、[配置发现](https://github.com/openai/codex/blob/main/codex-rs/hooks/src/engine/discovery.rs)、[命令执行](https://github.com/openai/codex/blob/main/codex-rs/hooks/src/engine/command_runner.rs)、[提交事件处理](https://github.com/openai/codex/blob/main/codex-rs/hooks/src/events/user_prompt_submit.rs)。以实际安装版本为准。
