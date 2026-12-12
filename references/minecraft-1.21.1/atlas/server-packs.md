# 资源包 · 1.21.1

[全局地图](index.md)

## 工作流

从包选择追到资源堆栈和重载监听器。

## 关键符号（归档行号）

### `net/minecraft/server/packs/resources/ReloadableResourceManager.java`

- class `ReloadableResourceManager` L20–76

- method `ReloadableResourceManager#createReload` L40–45

- method `ReloadableResourceManager#ReloadableResourceManager` L26–29

- method `ReloadableResourceManager#close` L32–34

- method `ReloadableResourceManager#registerReloadListener` L36–38

- field `ReloadableResourceManager#LOGGER` L21–21

- field `ReloadableResourceManager#resources` L22–22

### `net/minecraft/server/packs/linkfs/LinkFSPath.java`

- class `LinkFSPath` L27–397

- method `LinkFSPath#endsWith` L180–206

- method `LinkFSPath#startsWith` L152–177

- method `LinkFSPath#relativize` L244–263

- method `LinkFSPath#equals` L294–313

- field `LinkFSPath#DIRECTORY_ATTRIBUTES` L28–38

- field `LinkFSPath#FILE_ATTRIBUTES` L39–49

### `net/minecraft/server/packs/resources/FallbackResourceManager.java`

- class `FallbackResourceManager` L31–376

- method `FallbackResourceManager#listResources` L155–199

- method `FallbackResourceManager#getResourceStack` L98–139

- method `FallbackResourceManager#listPackResources` L249–281

- method `FallbackResourceManager#listResourceStacks` L284–314

- field `FallbackResourceManager#LOGGER` L32–32

- field `FallbackResourceManager#fallbacks` L33–33

### `net/minecraft/server/packs/FilePackResources.java`

- class `FilePackResources` L24–213

- method `FilePackResources#getNamespaces` L66–90

- method `FilePackResources#listResources` L109–132

- method `FilePackResources.SharedZipFileAccess#getOrCreateZipFile` L181–197

- method `FilePackResources.FileResourcesSupplier#openFull` L152–167

- field `FilePackResources#LOGGER` L25–25

- field `FilePackResources#zipFileAccess` L26–26

### `net/minecraft/server/packs/linkfs/LinkFSProvider.java`

- class `LinkFSProvider` L33–196

- method `LinkFSProvider#checkAccess` L134–158

- method `LinkFSProvider#newDirectoryStream` L74–96

- method `LinkFSProvider#newByteChannel` L57–71

- method `LinkFSProvider#iterator` L81–89

- field `LinkFSProvider#SCHEME` L34–34

### `net/minecraft/server/packs/repository/Pack.java`

- class `Pack` L20–193

- method `Pack.Position#insert` L156–181

- method `Pack#readPackMetadata` L42–66

- method `Pack#getDeclaredPackVersions` L68–81

- method `Pack#equals` L136–142

- field `Pack#LOGGER` L21–21

- field `Pack#location` L22–22

### `net/minecraft/server/packs/linkfs/LinkFileSystem.java`

- class `LinkFileSystem` L20–187

- method `LinkFileSystem#getPath` L87–125

- method `LinkFileSystem#buildPath` L33–45

- method `LinkFileSystem.Builder#put` L157–166

- method `LinkFileSystem.Builder#put` L168–175

- field `LinkFileSystem#VIEWS` L21–21

- field `LinkFileSystem#PATH_SEPARATOR` L22–22

## 跨模块关系（静态导入证据）

- 被引用 [图形后端](com-mojang-blaze3d.md)：`com/mojang/blaze3d/font/SpaceProvider.java:16` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [基础设施](base.md)：`com/mojang/realmsclient/gui/screens/AddRealmPopupScreen.java:19` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [客户端](client.md)：`net/minecraft/client/Minecraft.java:190` 导入 `net.minecraft.server.packs.PackResources`

- 被引用 [界面](client-gui.md)：`net/minecraft/client/gui/GuiSpriteManager.java:11` 导入 `net.minecraft.server.packs.metadata.MetadataSectionSerializer`

- 被引用 [模型](client-model.md)：`net/minecraft/client/model/geom/EntityModelSet.java:6` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [客户端联机](client-multiplayer.md)：`net/minecraft/client/multiplayer/ClientConfigurationPacketListenerImpl.java:27` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 被引用 [粒子](client-particle.md)：`net/minecraft/client/particle/ParticleEngine.java:54` 导入 `net.minecraft.server.packs.resources.PreparableReloadListener`

- 被引用 [渲染](client-renderer.md)：`net/minecraft/client/renderer/BlockEntityWithoutLevelRenderer.java:23` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [实体渲染](client-renderer-entity.md)：`net/minecraft/client/renderer/entity/EntityRenderDispatcher.java:35` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [纹理](client-renderer-texture.md)：`net/minecraft/client/renderer/texture/AbstractTexture.java:9` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [客户端资源](client-resources.md)：`net/minecraft/client/resources/ClientPackSource.java:14` 导入 `net.minecraft.server.packs.BuiltInMetadata`

- 被引用 [核心容器](core.md)：`net/minecraft/core/RegistrationInfo.java:5` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 被引用 [数据生成](data.md)：`net/minecraft/data/metadata/PackMetadataGenerator.java:15` 导入 `net.minecraft.server.packs.FeatureFlagsMetadataSection`

- 被引用 [协议](network-protocol.md)：`net/minecraft/network/protocol/configuration/ClientboundSelectKnownPacks.java:9` 导入 `net.minecraft.server.packs.repository.KnownPack`

- 被引用 [资源标识](resources.md)：`net/minecraft/resources/FileToIdConverter.java:5` 导入 `net.minecraft.server.packs.resources.Resource`

- 被引用 [服务端](server.md)：`net/minecraft/server/Main.java:40` 导入 `net.minecraft.server.packs.repository.PackRepository`

- 被引用 [服务端命令](server-commands.md)：`net/minecraft/server/commands/DataPackCommand.java:20` 导入 `net.minecraft.server.packs.repository.Pack`

- 依赖 [工具](util.md)：`net/minecraft/server/packs/AbstractPackResources.java:13` 导入 `net.minecraft.util.GsonHelper`

- 依赖 [资源标识](resources.md)：`net/minecraft/server/packs/CompositePackResources.java:13` 导入 `net.minecraft.resources.ResourceLocation`

- 依赖 [基础设施](base.md)：`net/minecraft/server/packs/DownloadQueue.java:24` 导入 `net.minecraft.FileUtil`

- 依赖 [核心容器](core.md)：`net/minecraft/server/packs/DownloadQueue.java:26` 导入 `net.minecraft.core.UUIDUtil`

- 依赖 [游戏规则](world.md)：`net/minecraft/server/packs/FeatureFlagsMetadataSection.java:7` 导入 `net.minecraft.world.flag.FeatureFlagSet`

- 依赖 [文本](network-chat.md)：`net/minecraft/server/packs/PackLocationInfo.java:6` 导入 `net.minecraft.network.chat.Component`

- 依赖 [世界](world-level.md)：`net/minecraft/server/packs/repository/BuiltInPackSource.java:19` 导入 `net.minecraft.world.level.validation.DirectoryValidator`

- 依赖 [网络](network.md)：`net/minecraft/server/packs/repository/KnownPack.java:5` 导入 `net.minecraft.network.codec.ByteBufCodecs`

- 依赖 [世界存储](world-level-storage.md)：`net/minecraft/server/packs/repository/ServerPacksSource.java:20` 导入 `net.minecraft.world.level.storage.LevelResource`

- 被引用 [标签](tags.md)：`net/minecraft/tags/TagLoader.java:26` 导入 `net.minecraft.server.packs.resources.Resource`

- 被引用 [配方](world-item-crafting.md)：`net/minecraft/world/item/crafting/RecipeManager.java:29` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [结构生成](world-level-levelgen-structure.md)：`net/minecraft/world/level/levelgen/structure/pieces/StructurePieceSerializationContext.java:6` 导入 `net.minecraft.server.packs.resources.ResourceManager`

- 被引用 [世界存储](world-level-storage.md)：`net/minecraft/world/level/storage/LevelStorageSource.java:58` 导入 `net.minecraft.server.packs.repository.PackRepository`

## 排错

覆盖失效核对优先级和重载阶段。

## 查询

```text
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind class --topic server-packs ReloadableResourceManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind ref ReloadableResourceManager
python -X utf8 scripts/mc_atlas.py query --version 1.21.1 --kind line "net/minecraft/server/packs/resources/ReloadableResourceManager.java:20"
```

## 包覆盖

- `net.minecraft.server.packs`：16 文件

- `net.minecraft.server.packs.linkfs`：7 文件

- `net.minecraft.server.packs.metadata`：3 文件

- `net.minecraft.server.packs.metadata.pack`：2 文件

- `net.minecraft.server.packs.repository`：11 文件

- `net.minecraft.server.packs.resources`：18 文件
