# GeckoLib 模型缺失、动作不播和局部骨骼不动

以下只追踪[两个上游快照](index.md)的客户端缓存与播放代码。`1.21.1` 指 4.9.6，`main` 指 5.6-alpha-1。排查下游项目时先核对实际解析的依赖和模型覆写。缓存未命中时，还应查同一次资源重载中更早的解析错误。

## 模型缺失时会看到什么

- **1.21.1** 的 [GeoModel 第 114–119 行](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/model/GeoModel.java#L114-L119) 在模型未命中时抛异常。路径不含 `geo/` 时提示目录错误，含有该子串时报告 `Unable to find model`。通过子串检查仍需核对命名空间和完整路径。
- **main** 的 [BakedModelCache 第 34–50 行](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/cache/BakedModelCache.java#L34-L50) 会尝试去掉旧路径前后缀。路径发生变化便记录 `Superfluous prefix or suffix` 并重查，重查成功仍会留下这条错误日志。最终未命中才记录 `Unable to find model` 并返回 `MISSINGNO` 占位模型。

## 动画文件存在却找不到片段

先记下控制器请求的完整片段名，再按主文件和备用文件的顺序逐一核对。两个快照都在首次找到同名片段时返回。**全部失败时，最后一次查询决定如何区分缺文件和缺片段。** 例如主文件存在但缺少 `walk`，唯一的备用文件又不存在，就会进入缺文件分支。

**1.21.1** 的 [GeoModel 第 147–170 行](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/model/GeoModel.java#L147-L170) 在最后一个文件缺失时抛异常，路径不含 `animations/` 时提示目录错误，否则提示 `Unable to find animation file`。最后一个文件存在却没有片段时返回 `null`。[AnimationProcessor 第 44–65 行](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationProcessor.java#L44-L65) 捕获运行时异常，按错误消息去重记录，并让本次队列构建返回 `null`。普通的空返回值只会让该阶段不入队，不触发这条异常日志。

**main** 的 [GeoModel 第 61–65 行](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/model/GeoModel.java#L61-L65) 将主文件和备用列表交给 [BakedAnimationCache 第 27–60 行](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/cache/BakedAnimationCache.java#L27-L60)。每个候选未命中时都可能去掉旧前后缀重查。最终缺文件记录 `Unable to find animation file`，缺片段记录 `Unable to find animation`，两者均返回 `null`。日志打印的 `animationFile` 只在修正旧路径时更新，可能仍指向主文件。排查时要把备用列表一起查完。

## 只有某根骨骼不动

对照当前模型的骨骼名和已选片段的轨道名，尤其检查切换模型后沿用的动画。其他骨骼仍在运动且没有报错，也可能有单条轨道找不到目标。

- **1.21.1** 的 [crashIfBoneMissing 第 94–96 行](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/model/GeoModel.java#L94-L96) 默认返回 `false`。[正常播放第 605–613 行](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L605-L613) 找不到骨骼队列时默认跳过，开启检查后抛出 `Could not find bone`。[过渡第 526–534 行](https://github.com/bernie-g/geckolib/blob/cc08a276569a00597fecb8ed639874a5107aebd1/common/src/main/java/software/bernie/geckolib/animation/AnimationController.java#L526-L534) 先跳过缺快照的轨道，因此开启检查也可能走不到抛错分支。
- **main** 的 [BoneSnapshots 第 37–46 行](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/base/BoneSnapshots.java#L37-L46) 查不到骨骼时返回 `Optional.empty()`。[AnimationProcessor 第 85–114 行](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/animation/AnimationProcessor.java#L85-L114) 对当前轨道和上一动画的过渡复位都只写入存在的快照，缺失时静默跳过。附加层有独立处理，例如 [CustomBoneTextureGeoLayer 第 100 行](https://github.com/bernie-g/geckolib/blob/e1510b7cf7057b80a726864110b66c9e36d7272b/common/src/main/java/com/geckolib/renderer/layer/builtin/CustomBoneTextureGeoLayer.java#L100) 会记录缺骨错误并跳过。
