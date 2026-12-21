# Minecraft 1.21.1 源码地图

5364 个 Java 文件，347 个包，60 个板块，639153 行；声明 {'class': 7239, 'field': 36509, 'method': 48670}；语法恢复文件 0。

SHA-256：`ace808c11f4da46d1a09145d72fe5484f742675806acabfc61688846090cb471`

构建依赖 tree-sitter-language-pack==0.13.0。查询仅需标准库。版本由调用者按发行来源核实；存在 VERSION_STRING 时额外检查。

ref 精确匹配 Java 标识符，含声明、同名局部变量和导入，跳过注释和字符串。调用目标需另查接收者类型和重载。匿名类成员归入最近的命名类型。语法恢复文件可能漏报。侧别按包路径推测。

源码不入库；原文按文件和行号从同摘要 ZIP 获取，迁移后用 --source 指定。支持 --kind class/method/field/ref/line、--topic、--owner（包内类型名）、--limit。

## 板块

- [特征生成](world-level-levelgen-feature.md) · 166 文件 / 8 包

- [放置规则](world-level-levelgen-placement.md) · 24 文件 / 1 包

- [结构生成](world-level-levelgen-structure.md) · 125 文件 / 8 包

- [世界生成](world-level-levelgen.md) · 103 文件 / 9 包

- [群系](world-level-biome.md) · 22 文件 / 1 包

- [区块](world-level-chunk.md) · 53 文件 / 3 包

- [方块实体](world-level-block-entity.md) · 74 文件 / 3 包

- [方块状态](world-level-block-state.md) · 42 文件 / 4 包

- [方块](world-level-block.md) · 302 文件 / 3 包

- [流体材质](world-level-material.md) · 11 文件 / 1 包

- [战利品](world-level-storage-loot.md) · 127 文件 / 8 包

- [世界存储](world-level-storage.md) · 18 文件 / 1 包

- [光照](world-level-lighting.md) · 15 文件 / 1 包

- [寻路](world-level-pathfinder.md) · 15 文件 / 1 包

- [世界](world-level.md) · 124 文件 / 13 包

- [行为](world-entity-ai-behavior.md) · 114 文件 / 3 包

- [目标](world-entity-ai-goal.md) · 73 文件 / 2 包

- [实体智能](world-entity-ai.md) · 81 文件 / 11 包

- [玩家](world-entity-player.md) · 9 文件 / 1 包

- [抛射物](world-entity-projectile.md) · 31 文件 / 2 包

- [实体](world-entity.md) · 286 文件 / 26 包

- [配方](world-item-crafting.md) · 45 文件 / 1 包

- [物品](world-item.md) · 210 文件 / 9 包

- [容器](world-inventory.md) · 60 文件 / 2 包

- [物理](world-phys.md) · 26 文件 / 2 包

- [状态效果](world-effect.md) · 20 文件 / 1 包

- [伤害](world-damagesource.md) · 12 文件 / 1 包

- [注册表](core-registries.md) · 3 文件 / 1 包

- [数据组件](core-component.md) · 9 文件 / 1 包

- [粒子参数](core-particles.md) · 15 文件 / 1 包

- [核心容器](core.md) · 47 文件 / 3 包

- [资源标识](resources.md) · 10 文件 / 1 包

- [标签](tags.md) · 24 文件 / 1 包

- [协议](network-protocol.md) · 279 文件 / 11 包

- [文本](network-chat.md) · 53 文件 / 3 包

- [网络](network.md) · 48 文件 / 3 包

- [服务端世界](server-level.md) · 38 文件 / 2 包

- [资源包](server-packs.md) · 57 文件 / 6 包

- [服务端命令](server-commands.md) · 92 文件 / 2 包

- [命令](commands.md) · 116 文件 / 12 包

- [服务端](server.md) · 93 文件 / 11 包

- [实体渲染](client-renderer-entity.md) · 169 文件 / 3 包

- [纹理](client-renderer-texture.md) · 32 文件 / 3 包

- [渲染](client-renderer.md) · 128 文件 / 9 包

- [界面](client-gui.md) · 315 文件 / 30 包

- [模型](client-model.md) · 125 文件 / 4 包

- [粒子](client-particle.md) · 73 文件 / 1 包

- [客户端联机](client-multiplayer.md) · 56 文件 / 5 包

- [客户端资源](client-resources.md) · 81 文件 / 10 包

- [客户端](client.md) · 129 文件 / 16 包

- [图形后端](com-mojang-blaze3d.md) · 75 文件 / 9 包

- [二进制标签](nbt.md) · 40 文件 / 2 包

- [数据生成](data.md) · 172 文件 / 19 包

- [数据迁移](util-datafix.md) · 306 文件 / 3 包

- [工具](util.md) · 203 文件 / 21 包

- [进度](advancements.md) · 111 文件 / 2 包

- [声音](sounds.md) · 6 文件 / 1 包

- [统计](stats.md) · 10 文件 / 1 包

- [游戏规则](world.md) · 66 文件 / 6 包

- [基础设施](base.md) · 195 文件 / 18 包
