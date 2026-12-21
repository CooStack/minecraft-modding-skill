# Minecraft 26.4 源码地图

7536 个 Java 文件，573 个包，60 个板块，797349 行；声明 {'class': 10243, 'field': 51215, 'method': 62189}；语法恢复文件 36。

SHA-256：`16ddd963a1db7fc8dec193f849fc1c80e68a8399989bd4f5df313adfd297e44b`

构建依赖 tree-sitter-language-pack==0.13.0。查询仅需标准库。版本由调用者按发行来源核实；存在 VERSION_STRING 时额外检查。

ref 精确匹配 Java 标识符，含声明、同名局部变量和导入，跳过注释和字符串。调用目标需另查接收者类型和重载。匿名类成员归入最近的命名类型。语法恢复文件可能漏报。侧别按包路径推测。

源码不入库；原文按文件和行号从同摘要 ZIP 获取，迁移后用 --source 指定。支持 --kind class/method/field/ref/line、--topic、--owner（包内类型名）、--limit。

## 板块

- [特征生成](world-level-levelgen-feature.md) · 136 文件 / 7 包

- [放置规则](world-level-levelgen-placement.md) · 26 文件 / 1 包

- [结构生成](world-level-levelgen-structure.md) · 134 文件 / 9 包

- [世界生成](world-level-levelgen.md) · 173 文件 / 15 包

- [群系](world-level-biome.md) · 22 文件 / 1 包

- [区块](world-level-chunk.md) · 56 文件 / 3 包

- [方块实体](world-level-block-entity.md) · 86 文件 / 3 包

- [方块状态](world-level-block-state.md) · 46 文件 / 4 包

- [方块](world-level-block.md) · 354 文件 / 4 包

- [流体材质](world-level-material.md) · 12 文件 / 1 包

- [战利品](world-level-storage-loot.md) · 194 文件 / 10 包

- [世界存储](world-level-storage.md) · 23 文件 / 1 包

- [光照](world-level-lighting.md) · 15 文件 / 1 包

- [寻路](world-level-pathfinder.md) · 15 文件 / 1 包

- [世界](world-level.md) · 152 文件 / 15 包

- [行为](world-entity-ai-behavior.md) · 119 文件 / 3 包

- [目标](world-entity-ai-goal.md) · 73 文件 / 2 包

- [实体智能](world-entity-ai.md) · 87 文件 / 11 包

- [玩家](world-entity-player.md) · 14 文件 / 1 包

- [抛射物](world-entity-projectile.md) · 39 文件 / 5 包

- [实体](world-entity.md) · 403 文件 / 56 包

- [配方](world-item-crafting.md) · 70 文件 / 2 包

- [物品](world-item.md) · 255 文件 / 12 包

- [容器](world-inventory.md) · 65 文件 / 2 包

- [物理](world-phys.md) · 28 文件 / 2 包

- [状态效果](world-effect.md) · 22 文件 / 1 包

- [伤害](world-damagesource.md) · 12 文件 / 1 包

- [注册表](core-registries.md) · 16 文件 / 2 包

- [数据组件](core-component.md) · 32 文件 / 2 包

- [粒子参数](core-particles.md) · 23 文件 / 1 包

- [核心容器](core.md) · 71 文件 / 3 包

- [资源标识](resources.md) · 12 文件 / 1 包

- [标签](tags.md) · 30 文件 / 1 包

- [协议](network-protocol.md) · 303 文件 / 11 包

- [文本](network-chat.md) · 63 文件 / 5 包

- [网络](network.md) · 58 文件 / 3 包

- [服务端世界](server-level.md) · 42 文件 / 2 包

- [资源包](server-packs.md) · 55 文件 / 6 包

- [服务端命令](server-commands.md) · 112 文件 / 3 包

- [命令](commands.md) · 150 文件 / 11 包

- [服务端](server.md) · 223 文件 / 25 包

- [实体渲染](client-renderer-entity.md) · 294 文件 / 4 包

- [纹理](client-renderer-texture.md) · 38 文件 / 3 包

- [渲染](client-renderer.md) · 399 文件 / 34 包

- [界面](client-gui.md) · 484 文件 / 39 包

- [模型](client-model.md) · 270 文件 / 76 包

- [粒子](client-particle.md) · 89 文件 / 1 包

- [客户端联机](client-multiplayer.md) · 63 文件 / 5 包

- [客户端资源](client-resources.md) · 112 文件 / 14 包

- [客户端](client.md) · 205 文件 / 25 包

- [图形后端](com-mojang-blaze3d.md) · 93 文件 / 11 包

- [二进制标签](nbt.md) · 44 文件 / 2 包

- [数据生成](data.md) · 177 文件 / 17 包

- [数据迁移](util-datafix.md) · 420 文件 / 3 包

- [工具](util.md) · 336 文件 / 31 包

- [进度](advancements.md) · 115 文件 / 4 包

- [声音](sounds.md) · 6 文件 / 1 包

- [统计](stats.md) · 10 文件 / 1 包

- [游戏规则](world.md) · 126 文件 / 11 包

- [基础设施](base.md) · 434 文件 / 41 包
