# 资源包 · 26.4

[全局地图](index.md)

## 工作流

从包选择追到资源堆栈和重载监听器。

## 关键符号（归档行号）

### `net/minecraft/server/packs/resources/ReloadableResourceManager.java`

- class `ReloadableResourceManager` L19–77

- method `ReloadableResourceManager#createReload` L39–46

- method `ReloadableResourceManager#ReloadableResourceManager` L25–28

- method `ReloadableResourceManager#close` L31–33

- method `ReloadableResourceManager#registerReloadListener` L35–37

- field `ReloadableResourceManager#LOGGER` L20–20

- field `ReloadableResourceManager#resources` L21–21

### `net/minecraft/server/packs/linkfs/LinkFSPath.java`

- class `LinkFSPath` L28–373

- method `LinkFSPath#endsWith` L156–184

- method `LinkFSPath#startsWith` L126–153

- method `LinkFSPath#equals` L272–293

- method `LinkFSPath#relativize` L222–241

- field `LinkFSPath#PATH_COMPARATOR` L29–29

- field `LinkFSPath#name` L30–30

### `net/minecraft/server/packs/resources/FallbackResourceManager.java`

- class `FallbackResourceManager` L30–363

- method `FallbackResourceManager#getResourceStack` L95–136

- method `FallbackResourceManager#listResources` L152–193

- method `FallbackResourceManager#listPackResources` L240–272

- method `FallbackResourceManager#listResourceStacks` L275–301

- field `FallbackResourceManager#LOGGER` L31–31

- field `FallbackResourceManager#fallbacks` L32–32

### `net/minecraft/server/packs/metadata/pack/PackFormat.java`

- class `PackFormat` L21–330

- method `PackFormat.IntermediaryFormat#validateNewFormat` L171–273

- method `PackFormat.IntermediaryFormat#validateOldFormat` L275–313

- method `PackFormat#validateHolderList` L34–61

- method `PackFormat.IntermediaryFormat#validate` L143–169

- field `PackFormat.IntermediaryFormat#PACK_CODEC` L105–113

- field `PackFormat.IntermediaryFormat#OVERLAY_CODEC` L114–121

### `net/minecraft/server/packs/FilePackResources.java`

- class `FilePackResources` L25–210

- method `FilePackResources#getNamespaces` L65–89

- method `FilePackResources#listResources` L108–131

- method `FilePackResources.SharedZipFileAccess#getOrCreateZipFile` L178–194

- method `FilePackResources.FileResourcesSupplier#openResources` L151–166

- field `FilePackResources#LOGGER` L26–26

- field `FilePackResources#zipFileAccess` L27–27

### `net/minecraft/server/packs/FixedPathPackResources.java`

- class `FixedPathPackResources` L28–210

- method `FixedPathPackResources#listResources` L78–100

- method `FixedPathPackResources#getResource` L108–124

- method `FixedPathPackResources#getMetadataSection` L132–147

- method `FixedPathPackResources#FixedPathPackResources` L37–49

- field `FixedPathPackResources#LOGGER` L29–29

- field `FixedPathPackResources#location` L30–30

### `net/minecraft/server/packs/PathPackResources.java`

- class `PathPackResources` L30–195

- method `PathPackResources#getNamespaces` L133–155

- method `PathPackResources#listPath` L102–119

- method `PathPackResources#validatePath` L47–62

- method `PathPackResources.PathResourcesSupplier#openResources` L178–193

- field `PathPackResources#LOGGER` L31–31

- field `PathPackResources#PATH_JOINER` L32–32

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/platform/IconSet.java:7` 导入 `net.minecraft.server.packs.PackMetadataResources`

- 被引用 [基础设施](base.md)：`net/minecraft/DetectedVersion.java:13` 导入 `net.minecraft.server.packs.metadata.pack.PackFormat`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:203` 导入 `net.minecraft.server.packs.PackResources`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/Gui.java:56` 导入 `net.minecraft.server.packs.resources.ReloadableResourceManager`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:36` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ParticleResources.java:36` 导入 `net.minecraft.server.packs.resources.PreparableReloadListener`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/CloudRenderer.java:21` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:32` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/Base64TextureProvider2d.java:14` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:13` 导入 `net.minecraft.server.packs.PackLocationInfo`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrationInfo.java:5` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 被引用 [数据生成](data.md)：`net/minecraft/data/metadata/PackMetadataGenerator.java:15` 导入 `net.minecraft.server.packs.FeatureFlagsMetadataSection`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/configuration/ClientboundSelectKnownPacks.java:9` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/FileToIdConverter.java:7` 导入 `net.minecraft.server.packs.resources.Resource`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:41` 导入 `net.minecraft.server.packs.repository.PackRepository`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DataPackCommand.java:39` 导入 `net.minecraft.server.packs.PackType`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/packs/FeatureFlagsMetadataSection.java:6` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/packs/FilePackResources.java:18` 导入 `net.minecraft.resources.Identifier`

- 依赖 [工具](util.md)：`net/minecraft/server/packs/FixedPathPackResources.java:23` 导入 `net.minecraft.util.FileUtil`

- 依赖 [基础设施](base.md)：`net/minecraft/server/packs/PackLocationInfo.java:5` 导入 `net.minecraft.ChatFormatting`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/packs/PackLocationInfo.java:6` 导入 `net.minecraft.network.chat.Component`

- 依赖 [世界](world-level.md)：`net/minecraft/server/packs/repository/BuiltInPackSource.java:16` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 依赖 [网络](network.md)：`net/minecraft/server/packs/repository/KnownPack.java:5` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/packs/repository/ServerPacksSource.java:18` 导入 `net.minecraft.world.level.storage.LevelResource`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagLoader.java:31` 导入 `net.minecraft.server.packs.resources.Resource`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/templatesystem/StructureTemplateManager.java:26` 导入 `net.minecraft.server.packs.PackType`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelStorageSource.java:62` 导入 `net.minecraft.server.packs.repository.PackRepository`

## 排错

覆盖失效核对优先级和重载阶段。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind class --topic server-packs ReloadableResourceManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind ref ReloadableResourceManager
python -X utf8 scripts/mc_atlas.py query --version 26.4 --kind line "net/minecraft/server/packs/resources/ReloadableResourceManager.java:19"
```

## 包覆盖

- `net.minecraft.server.packs`：15 文件

- `net.minecraft.server.packs.linkfs`：6 文件

- `net.minecraft.server.packs.metadata`：2 文件

- `net.minecraft.server.packs.metadata.pack`：3 文件

- `net.minecraft.server.packs.repository`：11 文件

- `net.minecraft.server.packs.resources`：18 文件
