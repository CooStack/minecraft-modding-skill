# 模块与源码定位表

[版本入口](index.md) · [动画与同步](animation.md) · [资源与绘制](rendering.md)

按 Git 树中的 Java 文件计数，含 package-info，不是公开 API 数量。包链接锁定提交；类名省略 .java。对照源码行号时先选版本和模块。

## 模块职责

- common 定义跨平台契约和核心算法。GeckoLibServices 是追查平台服务的起点，服务接口不等于具体发包、事件或重载注册已完成。
- Fabric 先找初始化器，再从客户端初始化和平台服务查注册；不要套用 NeoForge 的事件总线。
- Forge 与 NeoForge 分别查各自入口、客户端事件和服务实现；即使实现同名，也要核对服务声明、Mixin 配置和包注册。
- animatable 对应宿主、缓存和控制器所有权；animation 管播放决策和采样；constant 中票据标识数据用途，不赋予跨侧同步能力。
- loading 把外部定义转换为内部结构。math 下函数按通用计算、限制、随机、取整等分组，value 表示表达式节点；cache 的烘焙结果和实例历史要分开失效。
- model 负责资源寻址及模型钩子，renderer 负责姿态、额外图层、纹理与提交。event 是对外观察和干预点，mixin 是具体版本的插入机制，优先使用前者。
- network 按对象类型追触发或停止，platform 和 service 查加载器差异；object、util 及 helper 需回到调用者确认单位、可空性和执行侧。

## 4 · 1.21.1 · 212 个 Java 文件

### common

- [common/src/main/java/software/bernie/geckolib](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib)（2）：`GeckoLibConstants`、`GeckoLibServices`
- [animatable](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animatable)（6）：`GeoAnimatable`、`GeoBlockEntity`、`GeoEntity`、`GeoItem`、`GeoReplacedEntity`、`SingletonGeoAnimatable`
- [animatable/client](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animatable/client)（2）：`DeferredGeoRenderProvider`、`GeoRenderProvider`
- [animatable/instance](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animatable/instance)（3）：`AnimatableInstanceCache`、`InstancedAnimatableInstanceCache`、`SingletonAnimatableInstanceCache`
- [animatable/stateless](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animatable/stateless)（7）：`StatelessAnimatable`、`StatelessAnimationController`、`StatelessGeoBlockEntity`、`StatelessGeoEntity`、`StatelessGeoObject`、`StatelessGeoReplacedEntity`、`StatelessGeoSingletonAnimatable`
- [animation](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation)（9）：`AnimatableManager`、`Animation`、`AnimationController`、`AnimationProcessor`、`AnimationState`、`ContextAwareAnimatableManager`、`EasingType`、`PlayState`、`RawAnimation`
- [animation/keyframe](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/keyframe)（7）：`AnimationPoint`、`AnimationPointQueue`、`BoneAnimation`、`BoneAnimationQueue`、`Keyframe`、`KeyframeLocation`、`KeyframeStack`
- [animation/keyframe/event](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/keyframe/event)（4）：`CustomInstructionKeyframeEvent`、`KeyFrameEvent`、`ParticleKeyframeEvent`、`SoundKeyframeEvent`
- [animation/keyframe/event/builtin](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/keyframe/event/builtin)（1）：`AutoPlayingSoundKeyframeHandler`
- [animation/keyframe/event/data](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/keyframe/event/data)（4）：`CustomInstructionKeyframeData`、`KeyFrameData`、`ParticleKeyframeData`、`SoundKeyframeData`
- [animation/state](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/state)（1）：`BoneSnapshot`
- [cache](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/cache)（2）：`AnimatableIdCache`、`GeckoLibCache`
- [cache/object](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/cache/object)（5）：`BakedGeoModel`、`GeoBone`、`GeoCube`、`GeoQuad`、`GeoVertex`
- [cache/texture](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/cache/texture)（3）：`AnimatableTexture`、`AutoGlowingTexture`、`GeoAbstractTexture`
- [constant](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/constant)（2）：`DataTickets`、`DefaultAnimations`
- [constant/dataticket](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/constant/dataticket)（2）：`DataTicket`、`SerializableDataTicket`
- [loading](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading)（1）：`FileLoader`
- [loading/json](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/json)（1）：`FormatVersion`
- [loading/json/raw](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/json/raw)（13）：`Bone`、`Cube`、`FaceUV`、`LocatorClass`、`LocatorValue`、`MinecraftGeometry`、`Model`、`ModelProperties`、`PolyMesh`、`PolysUnion`、`TextureMesh`、`UVFaces`、`UVUnion`
- [loading/json/typeadapter](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/json/typeadapter)（2）：`BakedAnimationsAdapter`、`KeyFramesAdapter`
- [loading/math](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math)（4）：`MathParser`、`MathValue`、`MolangQueries`、`Operator`
- [loading/math/function](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math/function)（1）：`MathFunction`
- [loading/math/function/generic](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math/function/generic)（12）：`ACosFunction`、`ASinFunction`、`ATan2Function`、`ATanFunction`、`AbsFunction`、`CosFunction`、`ExpFunction`、`LogFunction`、`ModFunction`、`PowFunction`、`SinFunction`、`SqrtFunction`
- [loading/math/function/limit](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math/function/limit)（3）：`ClampFunction`、`MaxFunction`、`MinFunction`
- [loading/math/function/misc](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math/function/misc)（3）：`PiFunction`、`ToDegFunction`、`ToRadFunction`
- [loading/math/function/random](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math/function/random)（4）：`DieRollFunction`、`DieRollIntegerFunction`、`RandomFunction`、`RandomIntegerFunction`
- [loading/math/function/round](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math/function/round)（8）：`CeilFunction`、`FloorFunction`、`HermiteBlendFunction`、`LerpFunction`、`LerpRotFunction`、`MinAngleFunction`、`RoundFunction`、`TruncateFunction`
- [loading/math/value](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/math/value)（9）：`BooleanNegate`、`Calculation`、`CompoundValue`、`Constant`、`Group`、`Negative`、`Ternary`、`Variable`、`VariableAssignment`
- [loading/object](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/loading/object)（4）：`BakedAnimations`、`BakedModelFactory`、`BoneStructure`、`GeometryTree`
- [mixin/client](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/mixin/client)（3）：`BlockEntityWithoutLevelRendererMixin`、`LevelRendererMixin`、`TextureManagerMixin`
- [mixin/common](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/mixin/common)（3）：`AbstractContainerMenuMixin`、`ItemStackMixin`、`LivingEntityMixin`
- [model](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/model)（5）：`DefaultedBlockGeoModel`、`DefaultedEntityGeoModel`、`DefaultedGeoModel`、`DefaultedItemGeoModel`、`GeoModel`
- [model/data](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/model/data)（1）：`EntityModelData`
- [network/packet](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/network/packet)（16）：`BlockEntityAnimTriggerPacket`、`BlockEntityDataSyncPacket`、`EntityAnimTriggerPacket`、`EntityDataSyncPacket`、`MultiloaderPacket`、`SingletonAnimTriggerPacket`、`SingletonDataSyncPacket`、`StatelessBlockEntityPlayAnimPacket`、`StatelessBlockEntityStopAnimPacket`、`StatelessEntityPlayAnimPacket`、`StatelessEntityStopAnimPacket`、`StatelessSingletonPlayAnimPacket`、`StatelessSingletonStopAnimPacket`、`StopTriggeredBlockEntityAnimPacket`、`StopTriggeredEntityAnimPacket`、`StopTriggeredSingletonAnimPacket`
- [renderer](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/renderer)（7）：`GeoArmorRenderer`、`GeoBlockRenderer`、`GeoEntityRenderer`、`GeoItemRenderer`、`GeoObjectRenderer`、`GeoRenderer`、`GeoReplacedEntityRenderer`
- [renderer/layer](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/renderer/layer)（7）：`AutoGlowingGeoLayer`、`BlockAndItemGeoLayer`、`BoneFilterGeoLayer`、`FastBoneFilterGeoLayer`、`GeoRenderLayer`、`GeoRenderLayersContainer`、`ItemArmorGeoLayer`
- [renderer/layer/vanilla](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/renderer/layer/vanilla)（5）：`AttachedAnimatableRenderLayer`、`GeoBlockVanillaRenderLayer`、`GeoEntityVanillaRenderLayer`、`GeoItemVanillaRenderLayer`、`GeoObjectVanillaRenderLayer`
- [renderer/specialty](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/renderer/specialty)（4）：`DyeableGeoArmorRenderer`、`DynamicGeoBlockRenderer`、`DynamicGeoEntityRenderer`、`DynamicGeoItemRenderer`
- [resource](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/resource)（1）：`GeoGlowingTextureMeta`
- [service](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/service)（4）：`GeckoLibClient`、`GeckoLibEvents`、`GeckoLibNetworking`、`GeckoLibPlatform`
- [util](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/util)（7）：`ClientUtil`、`Color`、`CompoundException`、`GeckoLibUtil`、`InternalUtil`、`JsonUtil`、`RenderUtil`
- [util/helper](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/util/helper)（1）：`LevelRendererGeckoLibAccess`

- [配置：geckolib.mixins.json](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/resources/geckolib.mixins.json)

### fabric

- [fabric/src/main/java/software/bernie/geckolib](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/java/software/bernie/geckolib)（2）：`GeckoLib`、`GeckoLibClient`
- [event](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/java/software/bernie/geckolib/event)（2）：`GeckoLibEventsFabric`、`GeoRenderEvent`
- [mixin/client](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/java/software/bernie/geckolib/mixin/client)（1）：`HumanoidArmorLayerMixin`
- [network](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/java/software/bernie/geckolib/network)（1）：`GeckoLibNetworkingFabric`
- [platform](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/java/software/bernie/geckolib/platform)（2）：`GeckoLibClientFabric`、`GeckoLibFabric`

- [配置：software.bernie.geckolib.service.GeckoLibClient](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibClient)
- [配置：software.bernie.geckolib.service.GeckoLibEvents](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibEvents)
- [配置：software.bernie.geckolib.service.GeckoLibNetworking](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibNetworking)
- [配置：software.bernie.geckolib.service.GeckoLibPlatform](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/fabric/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibPlatform)

### forge

- [forge/src/main/java/software/bernie/geckolib](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/java/software/bernie/geckolib)（1）：`GeckoLib`
- [event](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/java/software/bernie/geckolib/event)（2）：`GeckoLibEventsForge`、`GeoRenderEvent`
- [mixin/client](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/java/software/bernie/geckolib/mixin/client)（1）：`HumanoidArmorLayerMixin`
- [network](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/java/software/bernie/geckolib/network)（1）：`GeckoLibNetworkingForge`
- [platform](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/java/software/bernie/geckolib/platform)（2）：`GeckoLibClientForge`、`GeckoLibForge`

- [配置：software.bernie.geckolib.service.GeckoLibClient](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibClient)
- [配置：software.bernie.geckolib.service.GeckoLibEvents](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibEvents)
- [配置：software.bernie.geckolib.service.GeckoLibNetworking](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibNetworking)
- [配置：software.bernie.geckolib.service.GeckoLibPlatform](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/forge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibPlatform)

### neoforge

- [neoforge/src/main/java/software/bernie/geckolib](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/java/software/bernie/geckolib)（2）：`GeckoLib`、`GeckoLibClient`
- [event](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/java/software/bernie/geckolib/event)（2）：`GeckoLibEventsNeoForge`、`GeoRenderEvent`
- [mixin/client](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/java/software/bernie/geckolib/mixin/client)（1）：`HumanoidArmorLayerMixin`
- [network](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/java/software/bernie/geckolib/network)（1）：`GeckoLibNetworkingNeoForge`
- [platform](https://github.com/bernie-g/geckolib/tree/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/java/software/bernie/geckolib/platform)（2）：`GeckoLibClientNeoForge`、`GeckoLibNeoForge`

- [配置：software.bernie.geckolib.service.GeckoLibClient](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibClient)
- [配置：software.bernie.geckolib.service.GeckoLibEvents](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibEvents)
- [配置：software.bernie.geckolib.service.GeckoLibNetworking](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibNetworking)
- [配置：software.bernie.geckolib.service.GeckoLibPlatform](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/neoforge/src/main/resources/META-INF/services/software.bernie.geckolib.service.GeckoLibPlatform)

## 5 · main · 355 个 Java 文件

### common

- [common/src/main/java/com/geckolib](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib)（4）：`GeckoLibClientConstants`、`GeckoLibConstants`、`GeckoLibServices`、`package-info`
- [animatable](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animatable)（7）：`GeoAnimatable`、`GeoBlockEntity`、`GeoEntity`、`GeoItem`、`GeoReplacedEntity`、`SingletonGeoAnimatable`、`package-info`
- [animatable/client](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animatable/client)（2）：`GeoRenderProvider`、`package-info`
- [animatable/instance](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animatable/instance)（4）：`AnimatableInstanceCache`、`InstancedAnimatableInstanceCache`、`SingletonAnimatableInstanceCache`、`package-info`
- [animatable/manager](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animatable/manager)（3）：`AnimatableManager`、`ContextAwareAnimatableManager`、`package-info`
- [animatable/stateless](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animatable/stateless)（8）：`StatelessAnimatable`、`StatelessAnimationController`、`StatelessGeoBlockEntity`、`StatelessGeoEntity`、`StatelessGeoObject`、`StatelessGeoReplacedEntity`、`StatelessGeoSingletonAnimatable`、`package-info`
- [animation](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation)（4）：`AnimationController`、`AnimationProcessor`、`RawAnimation`、`package-info`
- [animation/keyframehandler](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/keyframehandler)（2）：`AutoPlayingSoundKeyframeHandler`、`package-info`
- [animation/object](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/object)（4）：`EasingType`、`LoopType`、`PlayState`、`package-info`
- [animation/state](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/state)（8）：`AnimationPoint`、`AnimationTest`、`AnimationTimeline`、`BoneSnapshot`、`ControllerState`、`EasingState`、`KeyFrameEvent`、`package-info`
- [cache](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/cache)（6）：`AnimatableIdCache`、`BakedAnimationCache`、`BakedModelCache`、`GeckoLibResources`、`SyncedSingletonAnimatableCache`、`package-info`
- [cache/animation](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/cache/animation)（6）：`Animation`、`BakedAnimations`、`BoneAnimation`、`Keyframe`、`KeyframeStack`、`package-info`
- [cache/animation/keyframeevent](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/cache/animation/keyframeevent)（5）：`CustomInstructionKeyframeData`、`KeyFrameData`、`ParticleKeyframeData`、`SoundKeyframeData`、`package-info`
- [cache/model](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/cache/model)（7）：`BakedGeoModel`、`GeoBone`、`GeoLocator`、`GeoQuad`、`GeoVertex`、`ModelProperties`、`package-info`
- [cache/model/cuboid](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/cache/model/cuboid)（3）：`CuboidGeoBone`、`GeoCube`、`package-info`
- [constant](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/constant)（3）：`DataTickets`、`DefaultAnimations`、`package-info`
- [constant/dataticket](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/constant/dataticket)（3）：`DataTicket`、`OverridingDataTicket`、`package-info`
- [event](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/event)（2）：`GeoRenderEvent`、`package-info`
- [loading](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading)（1）：`package-info`
- [loading/definition/animation](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/definition/animation)（10）：`ActorAnimation`、`ActorAnimationParticleEffect`、`ActorAnimationSoundEffect`、`ActorAnimations`、`ActorBoneAnimation`、`ActorBoneAnimationEntry`、`ActorBoneAnimationKeyframe`、`ActorBoneAnimationKeyframeValues`、`DoubleOrString`、`package-info`
- [loading/definition/animation/object](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/definition/animation/object)（2）：`KeyframeTriplet`、`package-info`
- [loading/definition/geometry](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/definition/geometry)（15）：`Geometry`、`GeometryBone`、`GeometryCube`、`GeometryDefinition`、`GeometryDescription`、`GeometryLocator`、`GeometryPolyIndex`、`GeometryPolyIndices`、`GeometryPolyMesh`、`GeometryTextureMesh`、`GeometryUv`、`GeometryUvMapping`、`GeometryUvMappingDetails`、`GeometryUvPair`、`package-info`
- [loading/definition/geometry/object](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/definition/geometry/object)（5）：`GeometryQuadUvs`、`ModelFormatVersion`、`UvFaceRotation`、`VertexSet`、`package-info`
- [loading/loader](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/loader)（3）：`GeckoLibGsonLoader`、`GeckoLibLoader`、`package-info`
- [loading/math](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math)（5）：`MathParser`、`MathValue`、`MolangQueries`、`Operator`、`package-info`
- [loading/math/baked](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/baked)（3）：`BakedImmutableMathValue`、`BakedMathValue`、`BakedMutableMathValue`
- [loading/math/function](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/function)（2）：`MathFunction`、`package-info`
- [loading/math/function/generic](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/function/generic)（13）：`ACosFunction`、`ASinFunction`、`ATan2Function`、`ATanFunction`、`AbsFunction`、`CosFunction`、`ExpFunction`、`LogFunction`、`ModFunction`、`PowFunction`、`SinFunction`、`SqrtFunction`、`package-info`
- [loading/math/function/limit](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/function/limit)（4）：`ClampFunction`、`MaxFunction`、`MinFunction`、`package-info`
- [loading/math/function/misc](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/function/misc)（4）：`PiFunction`、`ToDegFunction`、`ToRadFunction`、`package-info`
- [loading/math/function/random](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/function/random)（5）：`DieRollFunction`、`DieRollIntegerFunction`、`RandomFunction`、`RandomIntegerFunction`、`package-info`
- [loading/math/function/round](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/function/round)（9）：`CeilFunction`、`FloorFunction`、`HermiteBlendFunction`、`LerpFunction`、`LerpRotFunction`、`MinAngleFunction`、`RoundFunction`、`TruncateFunction`、`package-info`
- [loading/math/value](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/loading/math/value)（10）：`BooleanNegate`、`Calculation`、`CompoundValue`、`Constant`、`Group`、`Negative`、`Ternary`、`Variable`、`VariableAssignment`、`package-info`
- [mixin/client](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/mixin/client)（13）：`BlockEntityRenderStateMixin`、`EntityRenderPipelineVariantMixin`、`EntityRenderStateMixin`、`EntityRendererMixin`、`HumanoidArmorLayerMixin`、`HumanoidModelMixin`、`MinecraftMixin`、`ModelFeatureRendererMixin`、`ModelMixin`、`PlayerModelMixin`、`SpecialModelWrapperMixin`、`TextureManagerMixin`、`package-info`
- [mixin/common](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/mixin/common)（7）：`AbstractContainerMenuMixin`、`HashedStackMixin`、`ItemStackMixin`、`LivingEntityMixin`、`SlotMixin`、`SynchronizedRemoteSlotMixin`、`package-info`
- [model](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/model)（6）：`DefaultedBlockGeoModel`、`DefaultedEntityGeoModel`、`DefaultedGeoModel`、`DefaultedItemGeoModel`、`GeoModel`、`package-info`
- [network](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/network)（1）：`package-info`
- [network/packet](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/network/packet)（1）：`MultiloaderPacket`
- [network/packet/blockentity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/network/packet/blockentity)（5）：`BlockEntityAnimTriggerPacket`、`StatelessBlockEntityPlayAnimPacket`、`StatelessBlockEntityStopAnimPacket`、`StopTriggeredBlockEntityAnimPacket`、`package-info`
- [network/packet/entity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/network/packet/entity)（5）：`EntityAnimTriggerPacket`、`StatelessEntityPlayAnimPacket`、`StatelessEntityStopAnimPacket`、`StopTriggeredEntityAnimPacket`、`package-info`
- [network/packet/singleton](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/network/packet/singleton)（5）：`SingletonAnimTriggerPacket`、`StatelessSingletonPlayAnimPacket`、`StatelessSingletonStopAnimPacket`、`StopTriggeredSingletonAnimPacket`、`package-info`
- [object](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/object)（4）：`CompoundException`、`DeferredCache`、`VanillaModelModifier`、`package-info`
- [renderer](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer)（7）：`GeoArmorRenderer`、`GeoBlockRenderer`、`GeoEntityRenderer`、`GeoItemRenderer`、`GeoObjectRenderer`、`GeoReplacedEntityRenderer`、`package-info`
- [renderer/base](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/base)（7）：`BoneSnapshots`、`GeoRenderState`、`GeoRenderer`、`GeoRendererInternals`、`PerBoneRender`、`RenderPassInfo`、`package-info`
- [renderer/internal](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/internal)（2）：`GeckolibItemSpecialRenderer`、`package-info`
- [renderer/layer](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/layer)（3）：`GeoRenderLayer`、`GeoRenderLayersContainer`、`package-info`
- [renderer/layer/builtin](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/layer/builtin)（7）：`AutoGlowingGeoLayer`、`BlockAndItemGeoLayer`、`CustomBoneTextureGeoLayer`、`ItemArmorGeoLayer`、`ItemInHandGeoLayer`、`TextureLayerGeoLayer`、`package-info`
- [renderer/specialty](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/specialty)（3）：`DirectionalProjectileRenderer`、`DyeableGeoArmorRenderer`、`package-info`
- [renderer/texture](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/texture)（2）：`GeckoLibAnimatedTexture`、`package-info`
- [service](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/service)（5）：`GeckoLibClient`、`GeckoLibEvents`、`GeckoLibNetworking`、`GeckoLibPlatform`、`package-info`
- [util](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/util)（7）：`ClientUtil`、`GeckoLibUtil`、`JsonUtil`、`MiscUtil`、`RenderStateUtil`、`RenderUtil`、`package-info`

- [配置：geckolib.mixins.json](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/resources/geckolib.mixins.json)

### fabric

- [fabric/src/main/java/com/geckolib](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib)（2）：`GeckoLib`、`GeckoLibClient`
- [event](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/event)（1）：`GeckoLibEventsFabric`
- [event/armor](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/event/armor)（4）：`CompileArmorRenderLayersEvent`、`CompileArmorRenderStateEvent`、`GeoArmorPreRenderEvent`、`package-info`
- [event/block](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/event/block)（4）：`CompileBlockRenderLayersEvent`、`CompileBlockRenderStateEvent`、`GeoBlockPreRenderEvent`、`package-info`
- [event/entity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/event/entity)（4）：`CompileEntityRenderLayersEvent`、`CompileEntityRenderStateEvent`、`GeoEntityPreRenderEvent`、`package-info`
- [event/item](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/event/item)（4）：`CompileItemRenderLayersEvent`、`CompileItemRenderStateEvent`、`GeoItemPreRenderEvent`、`package-info`
- [event/object](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/event/object)（4）：`CompileObjectRenderLayersEvent`、`CompileObjectRenderStateEvent`、`GeoObjectPreRenderEvent`、`package-info`
- [event/replacedentity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/event/replacedentity)（4）：`CompileReplacedEntityRenderLayersEvent`、`CompileReplacedEntityRenderStateEvent`、`GeoReplacedEntityPreRenderEvent`、`package-info`
- [network](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/network)（1）：`GeckoLibNetworkingFabric`
- [platform](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/java/com/geckolib/platform)（3）：`GeckoLibClientFabric`、`GeckoLibFabric`、`package-info`

- [配置：com.geckolib.service.GeckoLibClient](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibClient)
- [配置：com.geckolib.service.GeckoLibEvents](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibEvents)
- [配置：com.geckolib.service.GeckoLibNetworking](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibNetworking)
- [配置：com.geckolib.service.GeckoLibPlatform](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/fabric/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibPlatform)

### forge

- [forge/src/main/java/com/geckolib](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib)（2）：`GeckoLib`、`GeckoLibClient`
- [event](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/event)（1）：`GeckoLibEventsForge`
- [event/armor](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/event/armor)（4）：`CompileArmorRenderLayersEvent`、`CompileArmorRenderStateEvent`、`GeoArmorPreRenderEvent`、`package-info`
- [event/block](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/event/block)（4）：`CompileBlockRenderLayersEvent`、`CompileBlockRenderStateEvent`、`GeoBlockPreRenderEvent`、`package-info`
- [event/entity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/event/entity)（4）：`CompileEntityRenderLayersEvent`、`CompileEntityRenderStateEvent`、`GeoEntityPreRenderEvent`、`package-info`
- [event/item](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/event/item)（4）：`CompileItemRenderLayersEvent`、`CompileItemRenderStateEvent`、`GeoItemPreRenderEvent`、`package-info`
- [event/object](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/event/object)（4）：`CompileObjectRenderLayersEvent`、`CompileObjectRenderStateEvent`、`GeoObjectPreRenderEvent`、`package-info`
- [event/replacedentity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/event/replacedentity)（4）：`CompileReplacedEntityRenderLayersEvent`、`CompileReplacedEntityRenderStateEvent`、`GeoReplacedEntityPreRenderEvent`、`package-info`
- [network](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/network)（1）：`GeckoLibNetworkingForge`
- [platform](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/java/com/geckolib/platform)（3）：`GeckoLibClientForge`、`GeckoLibForge`、`package-info`

- [配置：com.geckolib.service.GeckoLibClient](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibClient)
- [配置：com.geckolib.service.GeckoLibEvents](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibEvents)
- [配置：com.geckolib.service.GeckoLibNetworking](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibNetworking)
- [配置：com.geckolib.service.GeckoLibPlatform](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/forge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibPlatform)

### neoforge

- [neoforge/src/main/java/com/geckolib](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib)（2）：`GeckoLib`、`GeckoLibClient`
- [event](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/event)（1）：`GeckoLibEventsNeoForge`
- [event/armor](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/event/armor)（4）：`CompileArmorRenderLayersEvent`、`CompileArmorRenderStateEvent`、`GeoArmorPreRenderEvent`、`package-info`
- [event/block](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/event/block)（4）：`CompileBlockRenderLayersEvent`、`CompileBlockRenderStateEvent`、`GeoBlockPreRenderEvent`、`package-info`
- [event/entity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/event/entity)（4）：`CompileEntityRenderLayersEvent`、`CompileEntityRenderStateEvent`、`GeoEntityPreRenderEvent`、`package-info`
- [event/item](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/event/item)（4）：`CompileItemRenderLayersEvent`、`CompileItemRenderStateEvent`、`GeoItemPreRenderEvent`、`package-info`
- [event/object](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/event/object)（4）：`CompileObjectRenderLayersEvent`、`CompileObjectRenderStateEvent`、`GeoObjectPreRenderEvent`、`package-info`
- [event/replacedentity](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/event/replacedentity)（4）：`CompileReplacedEntityRenderLayersEvent`、`CompileReplacedEntityRenderStateEvent`、`GeoReplacedEntityPreRenderEvent`、`package-info`
- [network](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/network)（1）：`GeckoLibNetworkingNeoForge`
- [platform](https://github.com/bernie-g/geckolib/tree/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/java/com/geckolib/platform)（3）：`GeckoLibClientNeoForge`、`GeckoLibNeoForge`、`package-info`

- [配置：com.geckolib.service.GeckoLibClient](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibClient)
- [配置：com.geckolib.service.GeckoLibEvents](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibEvents)
- [配置：com.geckolib.service.GeckoLibNetworking](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibNetworking)
- [配置：com.geckolib.service.GeckoLibPlatform](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/neoforge/src/main/resources/META-INF/services/com.geckolib.service.GeckoLibPlatform)
