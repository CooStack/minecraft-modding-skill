# Iris Shaders 源码库：从特效定位到执行点

先确定游戏版本、加载器、实际解析的 Iris 与 Sodium、图形后端，再选下面一行。三个版本都来自 [IrisShaders/Iris](https://github.com/IrisShaders/Iris)，以 `git ls-remote --symref` 核对 HEAD、按完整 SHA 读取源码；**分支快照不是已发布制品**。版本证据为各提交根 `build.gradle.kts:7-13`，不能拿分支名、运行配置或截图推断依赖。

| 分支与固定源码 | 构建声明 | 文件 / Java 文件 | 全量索引（按需搜索，勿整表加载） |
|---|---|---:|---|
| [1.21.1](https://github.com/IrisShaders/Iris/tree/12ea3bf16b39c0a70ec31dc9de1483c77bd3ccc3) | MC 1.21.1，Fabric API 0.103.0，Sodium 0.8.12-beta.1 | 898 / 727 | [文件](12ea3b/files.tsv) · [声明](12ea3b/symbols.tsv) · [调用](12ea3b/calls.tsv) |
| [26.3-new，采集时默认分支](https://github.com/IrisShaders/Iris/tree/40ce065d3791c50ba14cafcab99ffa84a14da720) | MC 26.3，NeoForge 26.3.0.115，Fabric API 0.160.5，Sodium 0.9.3-beta.5 | 958 / 798 | [文件](40ce06/files.tsv) · [声明](40ce06/symbols.tsv) · [调用](40ce06/calls.tsv) |
| [26.4](https://github.com/IrisShaders/Iris/tree/4f8a33f5ef82dc4916fcc35138edd8b0961e13e4) | MC 26.4，NeoForge 26.4.0.0-beta，Fabric API 0.169.2，Sodium 0.9.4 | 959 / 799 | [文件](4f8a33/files.tsv) · [声明](4f8a33/symbols.tsv) · [调用](4f8a33/calls.tsv) |

**按问题阅读**：[加载、重载、替换、帧缓冲与 uniform](pipeline.md)；[特效兼容决策、阴影、透明、Sodium 与检查表](effects.md)；[社区主线案例与失败路径](consumers.md)。只需判断版本时不必读取大表。

## 如何复核未列出的类

以本目录为工作目录。例如在 PowerShell 中查 26.4 的实际调用候选，再核对声明所在类与类型：

```powershell
Select-String 4f8a33/calls.tsv -Pattern "`tcopyPreTranslucentDepth$"
Select-String 4f8a33/symbols.tsv -SimpleMatch 'RenderTargets#copyPreTranslucentDepth('
Select-String 4f8a33/files.tsv -SimpleMatch 'mixins.iris.compat.sodium.json'
```

无表头，UTF-8，制表符分隔。`files` 是上游归档内全部普通文件相对路径和逐文件 SHA-256，含构建、加载器资源、GLSL、测试及非 Java 文件；`symbols` 是 `路径:始行-末行`、语法节点种类和带上下文的类、成员字段、方法或构造器声明；`calls` 是相同位置、外围声明名、调用短名。分别有 7,906 / 9,181 / 9,232 条声明，16,056 / 22,493 / 22,879 条调用。JDK 21 预览语法解析，只读 `parse()`，不做符号解析、注解处理或构建。调用限 Java 方法调用表达式，不含构造表达式和方法引用；匿名类、同名、重载、Lambda、注入与动态分派必须回到源码确认；隐式修饰符不能由空标记推断。全量指三个源码树的文件覆盖与 Java 语法索引，非全历史、逐行译文、二进制兼容保证或完整运行时调用图。

复核路径：将上表 `/tree/` 换为 `/blob/`，附 `/相对路径#L起行-L末行`。本仓库研究副本位于 `research/community-cache/iris/Iris-<完整 SHA>/`，不依赖它随技能安装。升级时重新获取对应提交，比较同路径文件哈希和方法签名，再重查消费者与加载器注入。不要从不同快照拼出一条调用链。

## 已有规则的适用范围

[渲染规则](../../agent-render-rules.md) 已要求核对 OpenGL 上限、现有兼容路径和触发条件；[兼容清单](../../shader-compatibility.md) 仍用于实施前检查。[26.3 说明](../../minecraft-26.3.md) 第 75 行区分阶段标记和程序替换，这个区分仍重要，但其 API 示例不属于 1.21.1。仅查旧文档容易漏掉独立的 26.4 分支；反过来，`26.3-new` 中的 `fabric/build.gradle.kts:123` 所含 `2026.4` 是 Nsight 路径，不是 MC 版本。26.4 相对默认分支连 `IrisApi`、`IrisPipelines`、`ExtendedShader`、`RenderTargets`、Vulkan 和 Sodium 混入均有文件差异，不能直接套用旧行号。
