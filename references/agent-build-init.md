### Project initialization requests

For an ordinary mod or gameplay creation request, including a first feature in an empty directory, follow [一句话创作流程](one-sentence.md) and select the infrastructure needed by the implementation. A request to create playable content establishes that scope. Do not ask the user to approve registries, tags, resources or technical modules individually. For a request explicitly limited to default initialization, apply the conservative default below. The scope questions below apply only to custom initialization when no feature, default or project evidence resolves the choice.

For custom initialization only, when the user's request matches the decoded value of `"\u521d\u59cb\u5316\u8fd9\u4e2aminecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMinecraft\u9879\u76ee"`, `"\u521d\u59cb\u5316\u8fd9\u4e2aMC\u9879\u76ee"`, or an equivalent Minecraft project initialization request, do not immediately scaffold everything. Apply the Project nature and architecture scope gate first, then inspect the project enough to identify loader/platform, Minecraft version, mapping set, source-set layout, main mod class, and current mod id. Then ask the user what initialization scope they want. The architecture check applies to all projects.

The clarification must cover whether to initialize any of these baseline areas. Ask about them across separate turns, one question per turn, and wait for the user's answer before asking the next question:

- Core identity: ensure the main mod class has a `public static final String MOD_ID = "...";` or equivalent static string constant.
- Registries: `sound`, `damageType`, `entity`, `particle`, `block`, `item`, `itemGroup`, `itemComponent`.
- Client bindings: `entityRenderer`, particle provider/client particle registration, and any renderer-only resource hooks required by the selected registries.
- Data generation: datagen bootstrap/providers for the selected content.
- Tags: `itemTags` and `blockTags`.
- Resources: create the relevant `resources/assets/<modid>/...` folders, such as `blockstates`, `models`, `models/block`, `models/item`, `textures`, `textures/block`, `textures/item`, `lang`, `particles`, `sounds`, and shader/render folders only if requested or required.
- Data resources: create relevant `resources/data/<modid>/...` folders for selected datagen/manual data needs, such as tags, damage types, loot tables, recipes, advancements, or worldgen.

For unresolved custom initialization, ask one concise question per turn before coding. Only after the project nature and architecture scope gate has classified the project may the implementation use a default initialization scope. If the user asks for "basic/default initialization" without choosing modules, use a conservative default for an ordinary feature project: `MOD_ID`, common registry holder classes for block/item/item group/sound/particle, matching resource folders, and datagen/tag skeletons only when the project already has a datagen convention or the user confirms datagen. For an API, integration, compatibility, plugin, extension, library, or platform project, first confirm the public extension points and compatibility boundary; do not apply the ordinary-feature default as a substitute for that design. Do not create entity, entity renderer, damage type, or item component scaffolding unless the user selects them or the project already clearly requires them.

### 2. Use the system-installed Gradle command

When a Gradle command is required for a Minecraft project, use the system-installed `gradle` command.

Requirements:

- Use `gradle` from the current system environment.
- Do not use `gradlew`, `gradlew.bat`, `./gradlew`, or another Gradle Wrapper entry point.
- If system `gradle` is missing, not on `PATH`, or not configured for the project, report that validation is blocked instead of invoking the wrapper.
- When reporting the command choice to the user, state which path was used only if it materially affects troubleshooting or reproducibility.

#### 可移植构建

初始化或调整依赖时用仓库坐标和项目已有的版本管理机制，不要拼接 Gradle 内部缓存路径或按文件存在与否静默切换来源。交付可构建源码、变更解析路径或发现本机回退时，按[冷热构建对照](build-evidence.md#冷热构建对照)核对来源、实际版本和发布包；缺少网络或环境时标明未验证的路径，不清空用户缓存。
