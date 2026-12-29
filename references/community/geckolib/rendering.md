# 资源如何变成一帧画面

[版本和提交](index.md) · [模块定位](modules.md) · [播放端](animation.md)

## 重载边界和失败语义

**4** `GeckoLibCache.registerReloadListener:53` → `reload:60–72`。模型与动画分别写入新表，`allOf` 后等待准备屏障，再在应用阶段替换表。`loadResources:113–134` 只取未排除命名空间下的 JSON，逐项建任务，join 时记录失败；报错后按资源 ID 查新表中哪些条目加载成功。动画 `75–90` 临时使用压缩缓存，`CompoundException` 可能留下空动画集合；模型 `93–108` 经 `FileLoader`、`GeometryTree.fromModel`、命名空间工厂烘焙。支持基线是几何格式 1.12.0，1.14.0 和 1.21.0 分支有警告。游戏版本另查构建声明。

4 的 `GeoModel:50–85,111,147` 传完整命名空间路径，例如 `demo:geo/press.geo.json`、`demo:animations/press.animation.json`、`demo:textures/block/press.png`。先查文件 ID，再查文件里的片段键和备用资源。`BakedModelFactory:113,127` 按命名空间选工厂；注册自定义烘焙逻辑要考虑对该命名空间内其他模型的影响。

**5** `GeckoLibResources:38–39,80–112` 改为 `assets/<命名空间>/geckolib/models/` 与 `geckolib/animations/`。`bakeResource:140–152` 查 loader、反序列化、烘焙、去前后缀；`findLoaderForFile:160–170` 匹配扩展名和谓词，否则回到底部 loader。自定义格式从 `GeckoLibUtil:83` 追到 `addLoader:66`，谓词应限制作用域。异常被记录，按替代值决定保留还是丢弃；`126–132` 会过滤重复键。切换扩展名时尤其要查规范化后是否撞名。

5 `stripPrefixAndSuffix:176–183` → `applyResources:187–191` 发布两份新缓存。`GeoModel:23–36,51–61` 区分模型、纹理、动画和后备；模型查询优先传规范化 ID，例如 `demo:press`，省去 4 中的 `geo/` 前缀。`BakedModelCache:37–46,59–74` 尝试修剪冗余路径并报错，仍找不到返回占位模型；这段兼容处理标了待移除。贴图路径按纹理入口单独核对。重载后重新按 ID 查对象，不长期持有旧模型或旧骨引用；先看加载错误，再看消费端缺键，避免把占位或空表误判为动画故障。

## 父子骨、立方体和 UV

4 `BakedModelFactory.constructBone:144–161` 建父骨后递归建子骨。骨枢轴翻转 X，旋转把 X、Y 取负再与 Z 一起从度转弧度。`constructCube:165–179` 将原点 X 转为 `-(origin.x + size.x) / 16`，Y、Z 与顶点尺寸按 16 换算；inflate 优先用立方体值，否则查骨。骨 pivot 和立方体顶点的单位换算要分开核对。子骨绕错点时先查父名和枢轴，再查是否额外做了第二次轴变换，不要用贴图偏移修正几何。

4 `buildQuads:53–69` → `GeoQuad.build:25` 把面与顶点、纹理宽高关联；`FaceUV:25–28` 处理逐面 uv_size。5 `Geometry:154` 对未定义父骨报错，`GeometryCube:57–72` 建六面。`GeometryUvPair:32–36` 对盒式 UV 的尺寸向下取整，`GeometryQuadUvs.ofBoxUv:13` 按方向排版；`GeometryUvMapping:49–56` 对逐面坐标、尺寸及旋转单独烘焙。小数尺寸模型出现缝隙时先区分这两条路径。

排查顺序：确认几何描述的纹理宽高与实际图一致 → 按真实展开图核对每面的起点、范围、方向和镜像 → 区分缺面、透明像素、背面剔除和法线异常 → 再查图层。先展开 UV 后绘制，不能把所有面挤到调色板色块。导出旋转 UV 前，分别核对目标版本支持的旋转角度和导出器的写入方式。

## 两套绘制协议

同一效果跨模型缺层、锁姿或换机位漂移，见[实体附着效果的诊断表与版本对照](entity-overlays.md)。下文的 4、5 仍指[研读快照](index.md)。

4 `GeoRenderer.defaultRender:126` 编排预处理、主体、图层与清理。`actuallyRender:186` → `renderRecursively:268` → `renderCubesOfBone:288`、`renderChildBones:305` → `renderCube:320`、`createVerticesOfQuad:349`。需要附着物时先考虑 `applyRenderLayersForBone:217`；整模附加效果看 `applyRenderLayers:228` 和 `reRender:171`。重复绘制时不要再推进一遍动画，切换材质后检查 `checkAndRefreshBuffer:401`。发光贴图、动态贴图与骨骼采样是不同路径，分别查 `AutoGlowingTexture`、`AnimatableTexture` 和 `TextureManagerMixin`。

5 先提取再提交。`GeoRendererInternals:115–128` 依次收集默认状态、渲染器、模型、图层、编译事件、Molang、控制器状态。提交时 `GeoRenderer.performRenderPass:107–132` 压栈、计算 RenderType、建 RenderPassInfo、收集 bone updater；预事件放行才做缩放、姿态、图层预处理、捕获姿态、主体任务、逐骨任务、图层任务。出栈和 `postRenderPass` 在该条件外。判断主体是否画出，需追踪主体任务的提交和执行。`GeoRendererInternals:148–157` 从票据读取控制器状态并生成骨快照，异常会被记录，故还应查客户端日志。

要改变对象本帧数据，在提取阶段填 `DataTickets`；要改变姿势，查 `adjustModelBonesForRender:165`；要加材质，用 `GeoRenderLayer` 和 `submitRenderTask`。4 即时调用顶点绘制，5 提交的任务可延后执行。提交前保存所需数据，避免任务依赖可变世界对象或已出栈的姿态。按方块、实体、物品、盔甲和替换实体分别查渲染器及事件，核实注入目标、缓冲协议和逻辑侧。
