# 从开发需求定位框架入口

先在项目中确认游戏版本、加载器、解析出的 API 版本、命名空间和源集。以下命令在技能根目录离线运行。**按任务找入口，读目标类声明，再查项目实际依赖的实现。** 数据生成另见 [Datagen 接线表](datagen.md)。

```powershell
python -X utf8 scripts/mc_framework.py topics -v 26.4 -l fabric --limit 50
python -X utf8 scripts/mc_framework.py route 库存传输 -v 26.4 -l neoforge --json
python -X utf8 scripts/mc_framework.py show 'ResourceHandler#*' -v 26.4 -l neoforge
python -X utf8 scripts/mc_framework.py search Provider -v 1.21.1 -l fabric --module data-generation
python -X utf8 scripts/mc_framework.py show '#registerGlobalReceiver' -v 1.21.1 -l fabric
python -X utf8 scripts/mc_framework.py modules -v 26.4 -l fabric --limit 60
```

| 已知信息 | 最短路径 |
|---|---|
| 一句需求 | `route 中文词` 或主题 ID。按词片段匹配，多意图分开查。`topics --full` 显示本组合的词表；[四列对照](routes.tsv)只用于比较。 |
| 包、类名片段 | `search 片段`，或 `search --module 模块片段`。`modules` 列出实际含声明的模块；NeoForge 用包片段如 `neoforge.common.data` 缩小范围。 |
| 类 / 字段 / 回调 | `show 类 --full` 看父类和接口，`show '类#*'` 看直接声明，`show '类#成员'` 查重载。重名用完整二进制类名，嵌套类用 `$`，构造器用 `<init>`。PowerShell 用单引号。 |
| 精确重载 | `--descriptor` 填发布 JAR 的原始 JVM 描述符（`desc`）；泛型签名单列。`--json` 返回 `artifact`、`module`、内嵌 JAR 路径、源文件名、访问标记、泛型与废弃标记。`flags` 是类访问位，`access` 是成员访问位；1 public、4 protected、8 static、16 final、1024 abstract。 |
| 未命中 | 依次查完整包名、父类、接口、同版原版图谱、独立模块或实际项目源码。`--all` 含私有、合成和内部实现，仅作追踪。退出码 0 命中、1 无结果、2 参数或数据库错误。 |
| 翻页 | 紧凑视图每页默认 6 条，`route` 默认 2 条，`--full` 或 `--json` 默认 12 条。`--limit` 设置条数，`--offset` 跳过已读条目。JSON 的 `truncated` 标明是否还有结果。 |

## 固定快照与边界

| 游戏 | 发布构件 | 加载器相关构件 | 类记录 | 字段和方法记录 |
|---|---|---|---:|---:|
| 1.21.1 | Fabric API 0.116.19+1.21.1 | Fabric Loader 0.20.1 | 2,225 | 16,356 |
| 1.21.1 | NeoForge 21.1.200 | FML 4.0.41、Bus 8.0.5 | 1,757 | 16,233 |
| 26.4 | Fabric API 0.169.3+26.4 | Fabric Loader 0.20.1 | 2,868 | 19,242 |
| 26.4 | NeoForge 26.4.0.24-beta | FML 13.0.0、Bus 8.0.5 | 2,112 | 18,380 |

按组合独立计数，包含内部类、编译器生成项及重复使用的 Loader/Bus。索引覆盖表中发布物的基础 class 声明，Fabric API 按元数据递归读内嵌模块，Loader 取 `net.fabricmc`；排除 `META-INF` 版本替换、模块描述符。默认列出公开类、公开及受保护成员，过滤常见实现包和合成成员。API 支持范围查框架文档；线程、客户端安全性和执行顺序查实际实现与调用点。方法体、完整注解、第三方依赖、独立测试库、Gradle 插件源码及其他历史构建需另查。

来源：[构件 URL 与 SHA-256](artifacts.json)。Fabric 使用 [官方 Maven](https://maven.fabricmc.net/net/fabricmc/)，NeoForge 21.1.200 和 Bus 来自本机 Gradle 缓存，26.4.0.24-beta 及两个 FML 来自 [BMCLAPI 镜像](https://bmclapi2.bangbang93.com/neoforge/list/26.4)，清单列出规范 Maven 地址。两版均依据对应 `moddev-config.json` 确认 NeoForm、FML 和 Bus 坐标。26.4 是游戏正式版，**NeoForge 本身为 beta**。哈希锁定本次输入，未用上游签名独立认证。保留项目实际依赖，禁止为匹配索引改版。

## 1.21.1 Yarn

```powershell
python -X utf8 scripts/yarn_docs.py --stats
python -X utf8 scripts/yarn_docs.py 'ItemStack#split' --descriptor '(I)Lnet/minecraft/item/ItemStack;' --json
python -X utf8 scripts/yarn_docs.py 'class_1799#method_7971'
python -X utf8 scripts/yarn_docs.py --search 'stack' --limit 3
```

[Yarn 1.21.1+build.3 v2](https://maven.fabricmc.net/net/fabricmc/yarn/1.21.1+build.3/yarn-1.21.1+build.3-v2.jar) 的 Tiny 映射包含 7,802 类、34,535 字段、43,587 方法、57,821 参数。双向查 Yarn ↔ intermediary，参数位置是 JVM 局部变量槽位，注释取自上游，行号指向 Tiny。`--search` 搜注释或准确参数名，裸成员名查声明类。1.21.1 Fabric `show --json` 额外返回 `yarn_desc`，只映射描述符内的对象类型；`method_…` 覆写名用 Yarn 查原版声明类。跨 Mojmap、Yarn 命名空间时，用项目 Loom 映射核对同一声明类、成员和描述符，再查 [原版 1.21.1](../minecraft-1.21.1/atlas/index.md) 或 [原版 26.4](../minecraft-26.4/atlas/index.md)。

## 便捷工具与核验

- **构建与源集**：先用系统 `gradle tasks --all` 确认 Loom、ModDevGradle 或 NeoGradle 实际创建的任务；多模块带 `:模块:` 前缀。用 `gradle :模块:dependencies --configuration compileClasspath` 和 `dependencyInsight --dependency fabric-api --configuration compileClasspath` 追版本，客户端或专用源集换成实际配置。不要运行 wrapper。
- **已有工具优先**：传输用 `route storage`，能力发现用 `lookup`，玩家附近发包用 `network`，重载顺序用 `reload`，有条件加载用 `conditions`。`search Helper`、`search Registry`、`search Builder`、`search Util` 可发现主题表以外的封装。先检查契约、事务提交、空值和线程，再决定是否复用。
- **实现与调用点**：原版行为查 `python -X utf8 scripts/mc_explain.py --version 26.4 ItemStack`。项目调用方查 `scripts/find_callers.py`，Kotlin 扩展查 `scripts/find_kotlin_extensions.py`。有 IDE 时按 [IDEA 桥接说明](../idea-mcp.md) 查精确版本源码、继承和调用方。没有现成扩展点才考虑 Mixin。
- **验证**：检查构建输出和资源路径，运行已授权的非客户端测试。`route test` 只查本地索引。Fabric 独立 GameTest 模块、NeoForge testframework 均须另核项目依赖。

## 可复现重建

按清单的文件名把 JAR 放入独立目录；默认重建先核对锁中的 URL 和摘要。Yarn 另核对 Tiny 摘要与总行数。更新构件时先在新目录使用 `--out 新目录 --initialize`，审核版本、路由、统计和哈希后再更换快照。

```powershell
python -X utf8 scripts/mc_framework_build.py '<缓存目录>'
python -X utf8 scripts/yarn_docs.py --build '<缓存目录>/yarn-1.21.1+build.3-v2.jar'
python -X utf8 -B -m unittest discover -s tests
```
