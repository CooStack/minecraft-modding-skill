"""提示词路由和本地经验检索。协议适配器只传入本轮文本与会话信息。"""
from contextlib import closing
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from time import perf_counter

import mc_environment as env
from mc_prompt_scope import ASSET_NOUN, EXTERNAL_KEY, guide_tasks, motion_cues, narrow_edit


INDEX = Path(__file__).resolve().parents[1] / 'assets/mc_hook.sqlite'
# 每行前几个词也用作该概念的检索词。别名与关联只影响召回，正文来自索引。
DOMAINS = {
    'machine': '机器 加工 设备 machine machines 磨粉机 灌溉器 自动化 烤炉 熔炉 furnace',
    'storage': '库存 余量 漏斗 容器 背包 存储 储存 存放 箱子 仓储 物品运输 输送管 管道 管道网络 物流网络 inventory mailbox storage hopper chest itemhandler 槽位 slot',
    'gui': '菜单 界面 面板 gui ui screen screens menu abstractcontainermenu containerscreen 进度条 窗口',
    'inventory_ui': '玩家背包 玩家物品栏 物品栏 快捷栏 热栏 playerinventory hotbar 玩家的背包 背包区 背包槽 玩家库存',
    'sync': '同步 快照 发包 网络 数据包传输 tracking payload custompacketpayload packet packets sync broadcast 迟加入 重连 联机 不刷新 不更新 不会更新 不一致 其他玩家',
    'side': '服务端 类加载 客户端 专服 服务器 server dedicated multiplayer client dist 单机 单人 联机 多人 noclassdeffounderror classnotfoundexception',
    'save': '存档 持久化 读档 保存 存盘 序列化 nbt compoundtag saveadditional loadadditional setchanged persistence persist 丢失 清零 重启 重进 重新进入 再进 退出游戏 reopen resets disappears',
    'tick': '轮询 调度 性能 缓存 tick ticks ticker getticker 卡顿 每刻 每帧 扫描 开销 tps mspt lag optimize performance',
    'block': '方块 方块实体 blockentity tileentity block blocks blockstate blockitem blockentities blockentitytype blockstates 阶梯 楼梯',
    'item': '物品 物品组件 道具 item items itemstack 组件 镐 工具 装备 datacomponenttype 掉落物',
    'entity': '实体 生物 怪物 entity entities entitytype mob mobs livingentity 动物 怪物生成 宠物',
    'recipe': '配方 合成表 合成 recipe recipes recipeserializer recipetype recipeinput',
    'datagen': '数据生成 生成器 数据包 datagen datagenerator datapack gathereddataevent gatherdataevent provider',
    'resource': '贴图 资源包 纹理 资源生成 资源 本地化 语言文件 翻译 简体中文 黑紫 紫黑 缺图 texture textures png lang localization assets',
    'model': '模型 建模 造型 骨骼 展开 uv blockbench bbmodel geomodel model models modeling 几何 透视 枢轴',
    'creature_art': '生物制作 生物建模 生物模型 生物动画',
    'mob_family': '家族辨识 生物变体 原版生物 原版模型 同族',
    'animation': '动画 动画控制器 关键帧 geckolib animation animations animationcontroller keyframe 插值 动作衔接 待机 最后一帧',
    'proportions': '灰模 体型 承力结构 负空间 成年体 成年 幼体 幼年 年龄比例 发育比例 幻想生物 躯干比例 juvenile',
    'locomotion': '重心转移 支撑足 步态 地面接触 脚滑 滑步 关节活动范围 生物力学 奔跑 行走 步行 跑步 爬行 倒退 移动平台 gait footfall',
    'limbs': '四肢 肢体姿态 生物姿态 肩胯 攀爬 屈伸 落脚',
    'object_motion': '物体运动 自由落体 抛物线 脱手 抛掷 投掷动作 离手 碰撞反弹 滑动摩擦 摆锤',
    'transmission': '机械结构 机械传动 连杆 传动比 齿轮 曲柄 啮合 机械臂 匀速旋转 联动旋转',
    'pose': '动画僵硬 动作发飘 停姿 蓄势 待机僵硬 动态停顿 定拍 预备姿态',
    'orientation': '末端定向 骨骼约束 逆向运动学 ik 末端朝向 转腕 lock_ik_target_rotation',
    'easing': '动画没力度 自动缓动 曲线平缓 提前减速 运动弧线 轨迹对照 插值降级 击停 拖影 强调帧 smear spline',
    'held_motion': '手持物品动画 手臂映射 映射臂 预览手臂 预览臂 基础握姿 握持控制骨骼 单手持物 双手持物 双手握持 第一人称动画 第三人称手臂 手臂拉伸 手臂过长 切槽 换弹 检视动画 持物动画 握点漂移 手在后撤',
    'loaded_ammo': '装填表现 搭箭 拉弦 拉弓 弓弦 弩箭 弩矢 箭杆 箭尾 弹弓 弹丸 上弦 离弦',
    'bb_io': '工程原生读写 导出贴图 保存工程 导出工程 工程写入',
    'motion': '运动轨迹 惯性 支撑转换 速度变化 加速 减速 急停 换向 转向 离地 着陆 起飞 落地',
    'response': '恢复力 弹性 振荡 阻尼 弹簧 回弹 回摆 抖动 震颤 振动 次级运动',
    'wing': '扑翼 上扑 收翼 翼腕 振翅 翼展 翼尖 扇翅 翅膀 下扑 flapping',
    'propulsion': '介质推进 尾鳍 尾推进 划水 游泳 水下推进 飞行动作 滑翔 滑翔机 悬停 倒飞 固定翼 propulsion glider hovering',
    'breakage': '开裂 破裂 断口 保持帧 壳片 破壳 孵化 孵育 破板 破损 碎片 松脱 hold_on_last_frame hatch fracture',
    'micro_motion': '微动作 眨眼 闭眼 表情 睁眼 待机 动作混合 动作打断 动作优先级 blink',
    'repeated_form': '重复结构 重复轮廓 脊刺 背鳍 甲片 羽列 鳞片 晶簇 散热片',
    'thin_form': '薄片 薄盒 法向厚度 厚薄比例 厚宽比 截面比例 厚度比例 侧壁太厚 薄面 叶片 花瓣 叶子 树叶 翼膜 膜面 帆布 收尖 透明裁边 透明裁切 透明裁轮廓 扁片纹理 侧面中空 像素裁边 方齿',
    'corolla': '花冠分件 花冠 花瓣 盛开的花 盘状花 花丛 花朵 花卉 corolla petals petal',
    'attachment': '附着位置 连接突兀 根部过渡 像纸片 像贴上去 硬插 接点 叶柄 叶基 无柄叶 翼根 鳍根 嵌板 直插榫 缠绕感',
    'form_context': '形态成因 自然感 生长感 拼装感 造型僵硬 受力不对 返工 改丑了 越做越丑 造型退步 不如原版',
    'clipping': '可见穿模 穿模 互穿 斜穿 穿帮 穿出 露尖 模型审查 模型验收 模型审计',
    'detail_focus': '可选细节 装饰抢焦 细节取舍 多余装饰 花蕊 花丝 抢焦',
    'stroke': '工作行程 空行程 机械动画 工件 加工进度 喷嘴 逐层沉积 3d打印 刀路',
    'material': '材质辨识 覆漆金属 像素簇 像素贴图 材质区分 色阶 木纹 木头质感 木质感 树皮纹理 材质试画 材质方向 根尖 炽热 尖端 热源 熔融 暗洞 换色 改色 recolor recolour 金属质感 金属近景 拉丝金属 硬表面 加工方向 碎亮块 磨损',
    'surface': '显露面 遮挡面 隐藏面 接合面 露出 显露 漏画 内侧 内壁 内腔 端面 背面 底面 断纹 色带 看不见 看不到 遮住 遮挡 反面 底部 脚底 足底 掌心 腹部 腹侧 仰视',
    'pattern': '交叉图案 跨面衔接 图案交点 交叉纹 跨缝 镜像接缝 条纹断裂',
    'paint': '同色涂装 同色分层 大面单调 色彩呼应 配色呼应 面板接缝 蒙皮 机身纹理 翼面纹理 板缝 分缝 漆面层次 亮簇方向',
    'density': '风格化写实 写实像素 原版兼容贴图 像素密度 纹素密度 低分辨率重绘 高分辨率参考 贴图降采样 孤立亮点 金属高光',
    'grouped': '成组造型 主次体量 造型层次 疏密关系 轮廓粘连 层间支撑 架空结构 多层薄板 支柱 斜撑 翼间 翼尖分层',
    'asset_review': '七项独立验收 模型验收 模型交付 视觉验收 观察距离 视觉目标 视觉焦点 过度简化',
    'one_sentence_art': '首稿构图',
    'tool_icon': '工具定形',
    'item_variant': '物品派生',
    'render': '渲染 渲染层 渲染顺序 render rendering renderer blockentityrenderer entityrenderer posestack 半透明 深度测试 深度写入 透明排序',
    'entity_overlay': '实体附着效果 模型附加层 贴面效果 贴合外壳',
    'shader': '着色器测试 着色器 光影 shader shaders iris glsl fsh vsh 后处理 framebuffer opengl 场景采样 渲染夹具 离屏渲染 画面折射 空间扭曲 屏幕空间折射 引力透镜 场景偏折 背景折射 热浪折射 场景形变 半透明遮挡',
    'particle': '特效设计 特效 粒子 视觉效果 光效 particle particles 尾迹 拖尾 光束 冲击波 vfx particleprovider',
    'vfx_light': '光束表现 光束 光柱 激光 能量束 环境取能 地表取能 能量流',
    'vfx_volume': '体积雾 雾团 烟云 爆发雾 吸积盘 旋流',
    'vfx_space': '世界锚定 世界空间特效 穿轴 近轴 穿过光束 穿过护盾 穿过结界 边界跟着镜头 特效跟着镜头 光柱漂移 离屏冲击 爆心离屏 冲击源离屏 全局反馈 背向爆炸 深度遮挡 半透明穿透 泛光硬切 面片感 纸片感 billboard',
    'vfx_review': '特效验收 特效返工 实机特效 特效衔接 阶段衔接 插值倒退 抽搐变大 跨刻抖动 插值抽搐 插值抖动 插值跳变 漏验 特效穿帮 多机位审查 多角度验收 运动流畅性 特效流畅性 高帧录像',
    'relation': '动态错位 方向对不上 束根脱离 副手浮空 移动时漂移 机位缺层 重复起势',
    'motion_review': '动作力度 刻间连续性 移动抽搐 动作软滑 牵引像平移 猛拉',
    'impact_frame': '画风突变 风格化突变 风格突变 风格化爆炸 瞬间变画风 画风切换 冲击帧 打击帧 爆炸画风变化 黑白斩击 水墨撕裂 限色剪影 反色闪屏 瞬间线稿化 局部空间错位 高速拉伸 破盾瞬间 故障失真',
    'vfx_timing': '动画平缓 线性曲线 冲击感 爆破感 爆发力 打击感 重量感 运动间距 挥击 后坐力 余烟 余波消失 残烟 烟尘消散 录像漏帧 没拍到重音 spacing hitstop',
    'camera': '第一人称镜头 摄像头震动 镜头震动 镜头抖动 相机震动 摄像机抖动 震屏 屏幕震动 受击倾斜 镜头后坐 冲刺变焦 动态视场 减震 晕动 fov',
    'sound': '音效 声音 音频 sound sounds soundevent ogg 循环声 循环音 音源 听到 听见 音色 音效风格 声音风格 环境音 音画同步 立体声 单声道 距离衰减 拟音 混音 声效 提示音 音响设计 音效库 听感 爆音 削波 试听 盲听 音画不同步 尾音 余响 foley sfx',
    'registry': '注册 注册表 注册事件 注册名 创造栏 旧键迁移 registry register deferredregister deferredholder registries',
    'build': '构建 打包 依赖 编译 运行包 源码包 发行包 双包 gradle build jar loom forgegradle neogradle runclient runserver classpath toolchain',
    'client_setup': '测试端 离屏客户端 客户端验收 客户端实测 启动客户端 客户端测试 实机验收 request_mod readytorun autoinstallrunclient minecraftmcpbackground',
    'ingame_regression': '游戏内测试 游戏内实测 游戏内回归 游戏内复测 游戏内快速测试 实机复测 客户端复测 进游戏测试 进游戏验证 实机验证 实机测试 实机实测 minecraft-tests task_batch script_start',
    'migration': '迁移 移植 映射 版本升级 升级 降级 迁到 迁至 mappings mojmap yarn parchment port migrate migration upgrade downgrade',
    'mixin': '注入 拦截 mixin mixins inject redirect shadow accessor overwrite invalidinjectionexception 注入点',
    'worldgen': '世界生成 结构 群系 矿脉 地形 生物群系 生成高度 生成密度 生成频率 自然生成 矿物分布 地形剖面 洞穴连通 biome worldgen feature structure jigsaw 维度 矿石',
    'discovery': '探索可遇性',
    'encounter': '遭遇实测',
    'placement': '自然结构落位',
    'provider_api': '对外接口契约',
    'decoration': '自然装饰密度',
    'slope': '坡面连续性',
    'passage': '连续通行 跨阶净空 进出受阻',
    'connections': '完工邻接 连接缺段',
    'cavity': '洞形连续性 洞壁重合',
    'intercept': '追击交会 冲锋漏判',
    'payload': '载物随动 逐槽展示',
    'payout': '领取结算 部分取货',
    'chunk': '区块 卸载 加载权 chunk chunks 走远',
    'test': '验证 测试 回归 gametest test testing smoke 验收 单测 单元测试 服务端测试 复测 回归入口 回归场景 伤害公式 纯算法 junit',
    'rename': '重命名 改名 等价重构 方法名 函数名 变量名 参数名 类名 rename',
    'architecture': '架构 复用 职责 重构 多加载器 公共逻辑 模块划分 architecture refactor architectury',
    'kotlin': 'kotlin 扩展函数 顶层 kt 协程',
    'api': '回调 联动 扩展 接口 兼容 api 集成 附属 addon integration overload 签名 重载 替换',
    'interaction': '交互 右键 右击 操作 interaction interact useon useitemon 放置 朝向 点击 空手回退 交互限制 禁止交互 被交互',
    'feedback': '物品提示 工具提示 物品描述 交互提示 弹教程 弹字 聊天提示 固定教学 默认教学 机制说明 配方发现 tooltip lore',
    'hit_check': '打不到 打不中 攻击判定 命中判定 攻击范围 误挥 近战判定 长按攻击 切换攻击',
    'crash': '崩溃 闪退 退出 异常 访问被拒绝 error crash exception errorhandling errored nocrash',
    'loot': '掉落 战利品 掉落表 宝箱奖励 loot loottable lootmodifier',
    'tag': '标签 物品标签 tag tags tagkey',
    'ai': '寻路 导航 行为 ai goal pathfinding brain navigation selector 仇恨 躲避',
    'effect': '状态效果 药水 增益 减益 状态效应 药效 mobeffect mobeffectinstance potion buff debuff',
    'command': '命令 指令 command commands brigadier dispatcher',
    'config': '配置 配置文件 config configuration toml',
    'energy': '能量 电容 供电 电量 能源 没电 有电 断电 受电 充电 放电 fe energy',
}
INTENTS = {
    'add': '新增 添加 新建 加入 加个 加 实现 制作 做一个 做个 做个新的 生成 add create implement make',
    'modify': '修改 改成 更改 调整 改为 change modify update',
    'fix': '修复 解决 修好 bug 修一下 fix broken failed',
    'diagnose': '排查 异常 报错 崩溃 分析 不会 不动 不更新 没有 丢失 失败 原因 找不到 错误 闪退 crash error exception debug diagnose duplicate',
    'optimize': '性能 优化 卡顿 开销 耗时 optimize performance lag',
    'refactor': '重构 抽取 拆分 refactor', 'migrate': DOMAINS['migration'],
    'replace': '替换 取代 废弃 replace deprecated', 'build': DOMAINS['build'],
    'render': DOMAINS['render'], 'server': '服务端 专服 服务器 server dedicated',
    'multiplayer': '多人 联机 同时 multiplayer dedicated 专服', 'persist': DOMAINS['save'],
    'resource': DOMAINS['resource'] + ' 音效 语言包', 'model': DOMAINS['model'] + ' 动画 animation geckolib',
    'test': DOMAINS['test'], 'design': '设计 方案 架构 design architecture',
    'consult': '如何 怎么 为什么 能否 区别 解释 原理 咨询 怎么办 怎么样 是否 how why explain what',
}
RELATED = {'sync': 'side', 'recipe': 'item', 'loot': 'item', 'ai': 'entity'}
CONDITIONS = [('machine storage', 'block save'), ('machine gui', 'sync'), ('chunk storage', 'save'),
              ('gui storage', 'item'), ('item model', 'resource'), ('entity interaction', 'ai')]
VFX = ('particle', 'shader', 'vfx_light', 'vfx_volume', 'vfx_space', 'vfx_review', 'impact_frame', 'vfx_timing', 'camera')
# 标记只管适用范围，不限制可检索的线索，也不提供排序加分。
BRIEF_DOMAINS = {DOMAINS[key].split()[0]: key for key in (
    'creature_art', 'mob_family', 'surface', 'one_sentence_art', 'tool_icon', 'item_variant', 'attachment', 'form_context', 'corolla', 'asset_review', 'relation',
    'loaded_ammo', 'bb_io', 'orientation', 'motion_review', *VFX)}
FLAT_ART = re.compile(r'图标|像素[画图]|物品贴图|手持图|持握图|\b(?:icons?|sprites?|pixel art)\b', re.I)
LOCAL_EDIT = re.compile(r'(?:只|仅)(?:改|换|调整|修改)|换色|改色|重着色|\brecolou?r\b', re.I)
ASSET_MECHANISMS = {*BRIEF_DOMAINS.values(), 'proportions', 'locomotion', 'limbs', 'object_motion', 'transmission',
                    'motion', 'response', 'wing', 'propulsion', 'breakage', 'micro_motion', 'repeated_form', 'material',
                    'thin_form', 'detail_focus', 'clipping', 'stroke', 'pattern', 'pose', 'easing', 'held_motion',
                    'paint', 'density', 'grouped'}
MEDIA_DOMAINS = ASSET_MECHANISMS | {'model', 'animation', 'resource', 'sound'}
MEDIA = 'references/experience/media.md'
MECHANISM_TAGS = {DOMAINS[key].split()[0]: key for key in ASSET_MECHANISMS}
SCENARIO_TAGS = {DOMAINS[key].split()[0]: key for key in (
    'discovery', 'encounter', 'decoration', 'slope', 'placement', 'provider_api',
    'passage', 'connections', 'cavity', 'intercept', 'payload', 'payout', 'entity_overlay')}
CHECK_TAGS = {DOMAINS[key].split()[0]: key for key in ('test', 'rename')}
SCOPE_TAGS = {**SCENARIO_TAGS, **CHECK_TAGS, **{DOMAINS[key].split()[0]: key for key in ('ingame_regression', 'client_setup')}}
# 单独命中媒介词时只查通则。
MEDIUM = set('模型 建模 造型 几何 图标 像素画 贴图 纹理 材质 动画 动作 渲染 特效 粒子 着色器 发光 音效 声音 物品 实体 方块 model models modeling animation texture particle particles shader vfx'.split())
# 推荐项目案例时还要匹配对象、媒介和一般操作之外的线索。
GENERAL_CUES = MEDIUM | set('机器 设备 菜单 界面 面板 库存 配方 效果 显示 数量 保留 持续 伤害 判定 生物 行为 注册 创造栏 玩家 客户端 服务端 目标'.split())
TECHNICAL = re.compile(r'注册|路径|配置|加载器|接口|渲染器|代码|控制器|数据建模|数学建模|\b(?:register|path|loader|renderer|controller)\b', re.I)
# 否定退化、删减等操作仍在讨论该对象；只有排除委托范围时才移除整段及其并列项。
EXCLUDE = re.compile(
    r'(?:不用|无需|不要|不必|别|禁止|不需要|不)(?:再|自动|主动)?(?:进(?:入)?|启(?:动)?|打开|开|跑|做|用)?(?:游戏内(?:测试|回归|验证|实测)|游戏|测试端|客户端(?:测试|实测|验收)?|实机(?:测试|复测|验证|验收)?|runclient)|'
    rf'(?:禁止|不得|不许|不准)\s*(?:使用|制作|添加|修改|做|改|用)?{ASSET_NOUN}(?:[、和与及]{ASSET_NOUN})*(?=\s*(?:[，。；！？,;!?\n]|$))|'
    rf'{ASSET_NOUN}(?:[、和与及]{ASSET_NOUN})*\s*(?:都|暂时|先|暂时都)?(?:不做|不改动?|不动|不需要|不涉及|不碰|不要|无需|(?:请?不要|别|无需|不能|禁止|不用)(?:再)?(?:做|动|改动?|修改|调整|碰))(?=\s*(?:[，。；！？,;!?\n]|$))|'
    r'(?:(?:不要|不用|不需要|无需)(?!\s*(?:再|随意|擅自|过度|直接|继续|随便|刻意)*'
    r'(?:把|将|让|删|减|简化|省|降|丢|损|破坏|压|牺牲|忽略|遗漏|跳过|去掉|砍|弱化|扁平|缩|改成|替换))'
    r'|不(?:涉及|修改|改动?|做|使用|碰|动|考虑|包含|含)|别(?:做|改|动|碰|用)|排除|(?<!不要)(?<!不得)(?<!别)忽略'
    r'|\b(?:without|no)\b(?!\s+(?:simplif|reduc|remov|discard|los|degrad|skipp|sacrific))|\bdo not (?:change|touch))'
    r'(?:(?!只[做要改需]|仅[做需改]|但[要需]|而[是要需做]|改为|代替|替代|取代|\b(?:but|only)\b)[^，。；！？,;!?\n]){0,40}', re.I)
OPT_OUT = re.compile(r'(?:(?:不许|不允许|不要|禁止|不得|不准|别|不|勿)\s*(?:再)?(?:参考|使用|调用|用|遵循)|'
                     r'(?:排除|禁用)(?=\s*(?:该|本|此|这个|这份|\$?minecraft-modding-guide|我的世界模组开发向导)))'
                     r'\s*(?:该|本|此|这个|这份)?\s*\$?(?:skill|技能(?!图标|特效|动画|伤害|冷却|按键|栏)|向导|我的世界模组开发向导|minecraft-modding-guide)', re.I)
MC = re.compile(r'minecraft|我的世界|模组|方块实体|联机|专服|区块|物品栏|合成表|掉落表|(?<![a-z0-9_])(?:mc|geckolib|blockbench(?:[ -]?mcp)?|bbmodel)(?![a-z0-9_])|\b(?:neoforge|forgegradle|fabricmc|blockentity\w*|tileentity|itemstack|deferredregister|mobeffect|gametest|recipeserializer|custompacketpayload)\b', re.I)
LOADERS = re.compile(r'(?<![a-z])(neoforge|forge|fabric|quilt)(?![a-z])')


def development_request(prompt):
    """跳过向导维护中的举例，保留单独提出的开发任务。"""
    if FLAT_ART.search(prompt) and re.search(
            r'无参[考照]|只按(?:题面|给定|提供的?)?文字|(?:禁止?|不许|不准|不得|不要|不用|不能|不允许|别|不)(?:再|去)?(?:看|用|使用|查看|查阅|查找|搜索|借助)?'
            r'(?:任何|所有|一切)?(?:外部|原版|外界)?(?:参[考照]|素材|样本|示例图|原图|图片|图像|贴图|图标|图例)|'
            r'(?:no|without)(?:external)?(?:references?|referenceimages?|examples?)', re.sub(r'\s+', '', prompt), re.I):
        # 封闭作画只读专页，避免通过检索提前泄露参照。
        return ''
    work = guide_tasks(prompt)
    # 只裁掉文字任务里作为定语的功能，不把同轮的独立改动、兼容性或实测要求一起裁掉。
    parts = re.split(r'([，。；,;\n]|(?:另外|同时|并且?|以及)(?=修复|修改|新增|添加|制作|测试|验证|实测|调整|优化))', work)
    for i in range(0, len(parts), 2):
        if re.fullmatch(r'\s*(?:其他|其余)?(?:注册\s*(?:ID|名)|存档|逻辑|行为|功能|动画|模型|贴图|特效|资源)\s*(?:保持)?(?:不动|不变|不改|照旧|未变)\s*', parts[i], re.I):
            parts[i] = ''
            continue
        kind = narrow_edit(parts[i])
        if kind in ('text', 'comment'):
            # “现象，只改文案”中现象是背景；保留明确要求另行修复、实测的前项。
            if (i >= 2 and parts[i-1] in ('，', ',') and re.match(r'\s*(?:只|仅)(?:需|要)?(?:改|修改|调整|换|补)', parts[i])
                    and not re.search(r'修复|修改|调整|解决|排查|实测|复测|验证|测试|检查|新增|实现|制作|优化|改成|修好', parts[i-2])
                    and narrow_edit(''.join(parts[i-2:i+1])) == kind):
                parts[i-2] = ''
            parts[i] = ''
        elif kind == 'refactor':
            parts[i] = ' '.join(re.findall('|'.join(DOMAINS['rename'].split()), parts[i], re.I))
    work = ''.join(parts)
    if work.strip(' ，。；,;\n') and (scope := re.search(r'minecraft|我的世界|模组|(?<![a-z])mc(?![a-z])', prompt, re.I)) and not MC.search(work):
        work = scope[0] + ' ' + work
    return work


def target_stack(text):
    """迁移只取目标段。比较多个版本但没有方向时，不能拼出一个用户未指定的组合。"""
    direction = re.search(r'(?:(?:迁移?|移植|升级|降级|切换|转换|适配|改)(?:到|至|为)|目标(?:版本|平台|环境)?[为是：:]|→|->|\b(?:port|migrat\w*|upgrad\w*|downgrad\w*)\b[^,;，；\n]{0,72}?\bto\b)', text, re.I)
    if direction:
        target = re.split(r'[，。；,;\n]|\bfrom\b|原(?:来|版本|工程|项目)|旧(?:版|工程|项目)', text[direction.end():], maxsplit=1, flags=re.I)[0]
        if LOADERS.search(target.casefold()) or re.search(env.VERSION, target):
            text = target
    def unique(values):
        return sorted(set(values)) if len(set(values)) == 1 else []
    return dict(versions=unique(re.findall(r'(?<![\d.])' + env.VERSION, text)), loaders=unique(LOADERS.findall(text.casefold())))


def normalize(text):
    words = re.sub(r'([a-z])([A-Z])', r'\1 \2', text).replace('_', ' ')
    words = re.sub(r'\b(block|tile)\s+entit(y|ies)\b', r'\1entit\2', words, flags=re.I)
    return words.casefold().replace('方块实体', 'blockentity').replace('数据生成', 'datagen')


def matches(text, dictionary):
    words = set(re.findall('[a-z][a-z0-9_]*', text))
    return {key: hits for key, aliases in dictionary.items()
            if (hits := [a for a in aliases.split() if (a in words if a.isascii() else a in text)])}


def card_id(owner, title, ordinal=1):
    return sha256(f'{owner}\0{title}\0{ordinal}'.encode()).hexdigest()[:12]


def preferences():
    """仅使用主动提供的 [有用次数, 无用次数]。无反馈中立，小样本向 0 收缩。"""
    raw = os.getenv('MC_HOOK_FEEDBACK', '')
    if not raw or len(raw) > 16384:
        return {}
    try:
        pairs = json.loads(raw)
    except (ValueError, RecursionError):
        return {}
    bias = {}
    if isinstance(pairs, dict):
        for key, pair in pairs.items():
            if (isinstance(pair, list) and len(pair) == 2 and
                    all(type(n) is int and 0 <= n <= 10**9 for n in pair)):
                up, down = pair
                bias[key] = round((up - down) / (up + down + 2), 4)
    return bias


def recommendation(key, relevance, bias):
    # 反馈只在通过范围、版本和证据门槛后排序，不用展示次数代替喜好。
    preference = bias.get(key, 0)
    return dict(id=key, relevance=round(relevance, 2), bias=preference,
                score=round(relevance + 2 * preference, 2))


def independent_terms(terms):
    """「爆炸特效」和它包含的「特效」只计一次。"""
    ordered = sorted(set(terms), key=lambda t: (-len(t), t))
    return [t for i, t in enumerate(ordered) if not any(t in longer for longer in ordered[:i])]


def system_evidence(terms):
    cues = independent_terms(terms)
    return len(cues) >= 2 and bool(set(cues) - GENERAL_CUES)


def cue_score(terms):
    # 有界计分，避免扩写同义词或堆砌领域词挤掉其他委托。
    return sum(sorted((3 if t in MEDIUM else 4 + min(6, len(t)) for t in independent_terms(terms)), reverse=True)[:3])


def asset_parts(text):
    """同一题材的无主语续句连读；新对象、独立委托和句末断开。"""
    finish = r'(?:只|仅)(?:改|换|调整|修改|替换|重绘)(?:颜色|配色|色|贴图|纹理|木纹|材质|的)+'
    for sentence in re.split(r'[。；;!?！？\n]', text):
        group = ''
        for part in re.split(r'[，,]', sentence):
            part = part.strip()
            if not part:
                continue
            if group and not (re.match(r'太|过于|不够|只剩|显得|看[着来]|看起来|像是|看不[清见]', part)
                              or (FLAT_ART.search(group) and re.fullmatch(r'.{1,8}(?:不变|不动|保持原样)', part))
                              or re.fullmatch(finish, part)
                              or re.fullmatch(r'(?:(?:minecraft|mc|我的世界)\s*)?' + finish, group, re.I)):
                yield group
                group = ''
            group = group + '，' + part if group else part
        if group:
            yield group
            yield '。'


def surface_edit(part):
    """识别局部改色或更换纹理的分句。"""
    return ((LOCAL_EDIT.search(part) or re.search(r'替换|重绘|更换|重画', part)) and
            re.search(r'颜色|配色|改色|换色|重着色|贴图|纹理|木纹|recolou?r|textures?', part, re.I))


AMMO_AXIS = re.compile(r'(?:箭[头杆身尾羽矢]|弩矢|弓身|弩身|弓臂|弹丸|弓|弩)的?(?:朝向|方向|指向|偏转|反了|歪了|对不上)')
GRIP_FAULT = re.compile(r'遮挡|挡住|遮住|盖住|只能?看[到见]|太[大小]|比例不对|朝向|方向反|方向错')


def loaded_ammo_cues(part):
    """装填物的外观、运动或交接；排除只借题材的图标、音效与数值。"""
    if FLAT_ART.search(part) or surface_edit(part) or re.search(r'进度条|上弦月|鞠躬|提琴|乐器|琴弓|弓弦乐', part):
        return []
    # 区分“给动作配音/做粒子动画”和“制作动作和特效”。
    if (re.search(r'配音|音效|声音|粒子|特效|\bvfx\b', part) and not
            re.search(r'建模|模型|骨骼|(?:动画|动作)[和与及、]|[和与及、](?:动画|动作)', part)):
        return []
    weapon = re.search(r'弹弓|弓弩|弓箭|(?<!琴)(?<!鞠)(?<!眉)弓(?!形|步|腰|背|着身)|弩|\b(?:bow|crossbow|longbow|shortbow|slingshot)\b', part)
    payload = re.search(r'(?<!火)箭(?:矢|杆|身|尾|羽)|弩矢|弹丸|装填物|外[露挂]弹药|\bnock\b|(?:空载|待机|射出后|放箭后).{0,6}有箭', part)
    draw = re.search(r'搭箭|放箭|离弦|拉弦|拉弓|开弓|撒放|弓弦', part)
    loading = re.search(r'装填|装弹|上弦', part)
    if not (weapon or payload or draw or (loading and re.search(r'弹药|石[子块]|投石|发射', part))):
        return []
    # 准星可用作显示轴的独立参照；只改准星或飞行判定不需要装填指导。
    axis = AMMO_AXIS.search(part)
    if '准星' in part and not axis:
        return []
    visual = re.search(r'建模|模型|造型|动画|动作|骨骼|挂点|渲染|装填表现|显隐|常驻|残留|留在弦|拉伸|伸长|变长|缩放|'
                       r'浮空|脱手|脱离|一直在|还在|[还仍也]有箭|自己拉|自己动|不像箭|\b(?:models?|animations?|bbmodel)\b', part)
    if not visual and not re.search(r'伤害|弹道计算|飞行判定|附魔|配方|数值', part):
        if draw or re.search(r'第[一三]人称|持握|手持|持物|视角|检视', part):
            visual = axis or re.search(r'(?:没有|缺少|缺了|看不见|看不到|只有).{0,5}手|(?:手|前臂|袖口|手臂).{0,4}挡', part)
    if not visual and weapon and not re.search(r'伤害|配方|冷却|附魔|数值|计时|逻辑|弹药数', part):
        visual = re.search(r'(?:做|制作|设计)一把|锁弦.{0,8}装[填弹]|(?:审查|检查).{0,8}(?:拉弓|空载|锁弦)|(?:箭|弹丸).{0,6}显示|显示.{0,6}(?:箭|弹丸)', part)
    if not visual:
        return []
    return list(dict.fromkeys(m[0] for m in (weapon, payload, draw, loading, visual) if m))


OTHER_ACTOR = re.compile(r'非玩家|不是玩家|生物|怪物|动物|骷髅|僵尸|村民|傀儡|机械手?臂|机器人|\b(?:mob|npc)\b', re.I)
CROUCH = re.compile(r'蹲下|下蹲|蹲姿|潜行|站蹲|蹲起|蹲着|一蹲')
RELATION_FAULT = re.compile(r'乱飘|飘[走飞在]|飞了|漂移|偏离|错位|脱离|脱手|浮空|悬空|折角|对不上|不对齐|不一致|跟不上|缺层|看不见着色器|重复起势|两次检视')


def motion_actor(context):
    # 观战者和被攻击的目标不决定动作发起者。
    actor = re.split(r'攻击(?!动画|动作)|击中|命中|打中|挥向|瞄准|指向', context, maxsplit=1)[0]
    actor = re.sub(r'玩家(?:的)?(?:视角|视野|镜头|观战|看到|看见|被)', '', actor)
    return actor, re.search(r'(?<!非)(?<!不是)玩家|真手', actor)


def held_motion_cues(part, previous, ammo):
    """只匹配玩家的持物动作。"""
    if FLAT_ART.search(part) or re.search('静态|雕像', part) or (surface_edit(part) and not re.search('映射|动作轨道', part)):
        return []
    # 省略持物者的动作续句沿用上句主体。被攻击的目标和观察视角都不决定持物者。
    context = part
    if previous and re.match(r'(?:(?:它|他|她|其)的?)?(?:[单双左右]手|手持|持物|换握|检视|换弹|切槽|手臂|拉弓|开弓|搭箭|拉弦)', part):
        context = previous + '，' + part
    actor, player = motion_actor(context)
    if not player and OTHER_ACTOR.search(actor):
        return []
    # 空手动作也有手臂轨道；只有实际持物、交接或明确要求映射时才查握姿。
    if re.search(r'空手|徒手|结印|不拿物品', context) and not (ammo or re.search(
            r'手持|持物|握[持点姿]|换握|切槽|换弹|映射|预览臂', context)):
        return []
    if ammo and not player and not re.search(r'真手|预览臂|手臂映射|映射臂|第一人称', actor):
        # 装填卡已说明手拉动作。持物者不明时，不预设使用玩家骨架。
        return []
    if direct := matches(part, {'held_motion': DOMAINS['held_motion']}):
        return direct['held_motion']
    if ammo and re.search(r'动画|动作|拉弓|开弓|拉弦|撒放|弓弦自己拉', part):
        return ammo
    view = re.search(r'第[一三]人称|手持|持物|检视|持握', part)
    limb = re.search(r'前臂|手臂|袖口|袖层|手掌|握柄|弓身|弓臂', part)
    fault = GRIP_FAULT.search(part)
    if view and limb and fault:
        return [view[0], limb[0], fault[0]]
    arm = re.search(r'双手手持|双手操作|双手(?=挥)|预览臂|真手', part)
    if not arm and (player or re.search(r'第一人称|第三人称|映射|握姿|换握|检视|持物', part)):
        arm = re.search(r'手臂|双臂|左右臂|手持|持物|[左右双]手', part)
    if not arm and player and re.search(r'换握|握姿|握点|检视', part):
        arm = player
    motion = re.search(r'(?<!键位)(?<!按键)映射|握姿|挥动|挥舞|挥扫|双手挥|换握|检视|动画|动作|轴滚|轨道', part)
    return [arm[0], motion[0]] if arm and motion else []


def visual_effects(text):
    """按可见形态、运动与表现问题匹配特效。"""
    # 跳过装备名中的「粒子」，保留同句的发射表现。
    text = re.sub(r'粒子(?=炮|枪|剑|刀|弓|弩|发射器|武器)', '', text)
    result = matches(text.casefold(), {d: DOMAINS[d] for d in VFX})
    # 分句筛掉只作图标题材、数值或配方的名词，不给后面的视觉分句虚增命中。
    forms = {d: result.pop(d) for d in ('vfx_light', 'vfx_volume') if d in result}
    for term in result.pop('particle', []):
        target = forms if term in ('光束', '冲击波') else result
        target.setdefault('particle', []).append(term)
    scenes = []
    for part in asset_parts(text):
        if part == '。' or FLAT_ART.search(part):
            scenes.append('。')
            continue
        if jitter := re.search(r'(?:插值|跨刻).{0,6}(?:抽搐|抖动|回跳|跳变)', part):
            result.setdefault('vfx_review', [jitter[0]])
        event = re.search(r'瞬间|命中时|落地时|冲击时|爆炸时|终爆时|击中时', part)
        style = re.search(r'变(?:成|为)?黑白|切换画风|明暗剪影|(?:瞬时|画面|场景)风格化', part)
        if event and style and '常驻' not in part:
            result.setdefault('impact_frame', [event[0], style[0]])
        visual = re.search(r'特效|粒子|画面|着色|泛光|亮芯|光晕|光效|遮挡|照亮|翻卷|散开|闪烁|\b(?:shader|vfx)\b', part, re.I)
        emission = re.search(r'(?:符文|纹路|光环|图案|阵纹|刀刃|晶体).{0,6}(?:发光|亮起)|发光(?:的)?(?:符文|纹路|轨迹|光环|图案|刀刃|晶体)', part)
        if not (visual or emission) and re.search(r'建模|模型|造型|贴图|纹理|伤害|判定|消耗|数值|配方|合成表|注册|掉落|冷却|能耗|吞噬|倍率|逻辑|接口|传输效率|音效|配音|声音|翻译', part):
            scenes.append('。')
            continue
        scenes.append(part)
        # 直接描述看到的形状、明暗或误读，不要求先说「特效」。
        luminous = emission or re.search(r'激光(?!器|炮|枪|剑|发射器)|火球|魔法阵|法阵|魔法球|法球|能量球|光球|电浆球|光刃|辉光|泛光(?!硬切)|(?:发射|射出|放出|施放|打出|做|生成|发光).{0,8}射线|射线(?:特效|光效)', part)
        if luminous and not re.search(r'不发光|无光|未激活|硬边警戒|只改声音|只改音效|只改名字|只改名称', part) and (visual or not re.search(r'检测|碰撞|求交|拾取|追踪算法|射线追踪|raycast', part, re.I)):
            result.setdefault('vfx_light', [luminous[0]])
        if re.search(r'玻璃|水面|水下|云层|穿过云|云前|云后', part) and re.search(r'遮挡|穿帮|穿透|盖住|盖掉|错序|翻转|特效不对|透射', part):
            result.setdefault('shader', ['半透明遮挡'])
        visual = visual or re.search(r'形态|轮廓|外观|表现|视觉|爆发|展开|同心[圆环]|亮度|硬边|泛白|像.{0,8}(?:带|环|塑料)|太像|看不[清见]|(?:太|过于|不够|偏|显得)(?:亮|暗|淡|刺眼|均匀|工整|规则|生硬|小|密|粗|细)', part)
        for domain, terms in forms.items():
            cues = [t for t in terms if t in part and (visual or t in {'体积雾', '雾团', '光束', '能量束', '光柱', '冲击波'})]
            if cues:
                result[domain] = list(dict.fromkeys([*result.get(domain, []), *cues]))
        source = re.search(r'(?:环境|周围|地表|地面|四周).{0,8}(?:取能|充能|抽取|吸取|汲取|汇聚)', part)
        if source and (visual or '效果' in part):
            result.setdefault('vfx_light', [source[0]])
    # 用同段的形态与变化识别隐含的视觉需求。
    scene = '，'.join(scenes)
    for part in scene.split('。'):
        shape = re.search(r'涟漪|波纹|光纹|光环|光晕|光柱|光带|流光|光斑|火花|冰晶|烟雾|辉光|残影|\b(?:ripples?|glow|aura)\b', part, re.I)
        change = re.search(r'浮现|闪烁|扩散|蔓延|荡开|泛起|消散|绽放|迸发|喷涌|环绕|折射|扭曲|\b(?:radiat\w+|spread\w*|expand\w*|fade\w*)\b', part, re.I)
        if shape and change and abs(shape.start() - change.start()) <= 45:
            result['particle'] = list(dict.fromkeys([*result.get('particle', []), shape[0], change[0]]))
            break
    if 'vfx_timing' in result and not re.search(r'动画|动作|运动|挥击|\banimations?\b', text, re.I):
        if set(result['vfx_timing']) <= {'后坐力', '爆发力', '重量感'} and not result.keys() & {'particle', 'shader'}:
            result.pop('vfx_timing')
    if result.keys() & {'particle', 'shader', 'vfx_light', 'vfx_volume'}:
        for domain, pattern in (
            ('vfx_space', r'三维|立体|空间|体积|穿越|绕行|光束|光柱|激光|护盾|盾面|地面|表面|墙面|岩壁|结界|屏障|黑洞|吸积盘|像纸片|翻面|3d'),
            ('shader', r'扭曲|折射|透镜|黑洞|吸积盘|热浪'),
            ('vfx_review', r'穿帮|流畅|连续性|验收|返工'),
        ):
            if cue := re.search(pattern, scene, re.I):
                result.setdefault(domain, [cue[0]])
    elif set(result.get('vfx_space', ())) <= {'纸片感', '面片感'} and re.search('模型|建模|贴图|叶片|翼膜', text):
        result.pop('vfx_space', None)
    return result


def blockbench_io(part):
    """只匹配工程或其资源的读写，区分“导出的模型”和“导出模型”。"""
    target = r'(?:bbmodel|blockbench|模型|工程|贴图|纹理|原图|png|动画|geo(?:\.json)?\b|json\b)(?!配置|代码|插件)'
    return re.search(rf'(?:提取|交付|保存|直写|写入|导出(?!的|后|时的|品|件)).{{0,8}}?{target}|'
                     rf'(?:直接|脚本|python|javascript)\s*(?:可以|能否|能)?(?:建模|(?:生成|创建|修改|编辑|修复).{{0,6}}?{target})|'
                     r'(?:直写|写入|导出|直接(?:修改|编辑|生成))(?=\s*(?:$|吗|么|呢|已拦截|被拦截|功能|失败|受阻))', part)


def player_pose_cues(context, fault):
    """蹲起时的最终动作；区分动作主体、观察者和仅借动作触发的其他效果。"""
    pose = CROUCH.search(context)
    motion = re.search(r'动画|动作', context)
    review = re.search(r'审查|检查|验收|回看', context)
    if not pose and not (motion and review):
        return []
    if surface_edit(context) or re.search(
            r'脚步声|音效|移速|容量|数量|静态|雕像|(?:烟雾|药水|粒子|镜头)动画', context):
        return []
    actor, player = motion_actor(context)
    if not player and OTHER_ACTOR.search(actor):
        return []
    identified = player or re.search(r'第[一三]人称|[主副]手', actor)
    # 主动审查玩家动画也要提醒，不能等到使用者先报告蹲姿故障。
    if not pose:
        return [identified[0], motion[0], review[0]] if identified else []
    # 列表项或追述故障时常省略主语；有其他明确动作主体时不推断为玩家。
    implicit = re.search(r'(?:^|[，:：.、])\s*(?:(?:mc|minecraft|我的世界|游戏内|实机|检查|回看|审查|验收)\s*)*$',
                         context[:pose.start()])
    if not (identified or implicit):
        return []
    target = re.search(r'身[体子]|躯干|肩膀?|袖层|披风|挂件|背包|持物|拉弓|举盾|手臂|武器', context)
    fault = fault or re.search(r'飞出去了|飞走了|偏了|腾空', context)
    if fault and target:
        return [pose[0], target[0], fault[0]]
    if motion and (identified or fault or review):
        return [pose[0], motion[0]]
    return []


POINT_ONLY = re.compile(r'(?:只|仅)(?:需要|要求|需|要|看|验|检查|关心)?(?:球心|位置|点位|落点)|(?:方向|朝向|姿态)(?:无关|不限|任意|不要求)')


def orientation_cues(part):
    # 单独的朝向、锁定、贴地也常指方块属性、相机或特效。只在末端关系里解释。
    if FLAT_ART.search(part) or POINT_ONLY.search(part) or re.search(r'只(?:改|换|画)(?:贴图|纹理|颜色)', part):
        return []
    cues = matches(part, {'orientation': DOMAINS['orientation']}).get('orientation', [])
    end = re.search(r'工作面|受力面|接触面|拳面|拳底|夹持面|夹爪|夹具|足底|脚底|脚掌|刀刃|剑刃|刃口|腕部|末端|机械臂|工具座|托盘|掌心|压板|吸盘', part)
    motion = re.sub(r'(?:方块(?:的)?(?:放置)?|放置)(?:朝向|方向)|水平方向|水平(?:移|滑|平移|运动)', '', part)
    direction = re.search(r'朝向|方向|朝[上下前后]|转向|扭转|翻转|偏转|倾斜|贴平|贴合|法向|水平|错面|对正|转角|旋转锁定|锁定旋转|orientation', motion)
    if end and direction:
        cues.extend([end[0], direction[0]])
    return cues


# 专名帮助识别只有名字的短委托；有派生关系时不依赖词表。通用物种名不能单独证明是 MC 委托。
MC_MOB = re.compile(r'苦力怕|幻翼|末影人|末影螨|末影龙|潜影贝|烈焰人|岩浆怪|凋灵|猪灵|疣猪兽|炽足兽|悦灵|监守者|循声守卫|嗅探兽|旋风人|嘎枝|劫掠兽|唤魔者|卫道士|溺尸|尸壳|沼骸|铁傀儡|雪傀儡|哞菇|远古守卫者|僵尸村民|\b(?:creeper|enderman|shulker|piglin|ghast)\b')
MOB_NAME = re.compile(r'村民|爬行者|骷髅|僵尸|恶魂|恼鬼|掠夺者|守卫者|史莱姆|\b(?:phantom|zombie|skeleton|villager|guardian)\b')
FAMILY = re.compile(r'变种|变体|亚种|同族|家族|近亲|派生|衍生|扩展(?!名|插件|工具|点|包)|保形|\b(?:variant|subspecies)\b')
BODY_ART = re.compile(r'模型|建模|造型|体型|灰模|轮廓|外形|外观|剪影|不像|认不出|看不出|\bmodel(?:ing)?\b')


def mob_family_cues(part):
    """生物本身是造型对象；贴图、装备、特效等只把它作为载体时不派发。"""
    if surface_edit(part) or re.search(r'(?:只|仅)(?:借|参考.{0,8}(?:画风|机制|玩法|行为)|(?:需要?|要)?(?:改|换|画|做)?(?:贴图|动画|特效|音效)$)|独立物种|全新物种|无关|(?:模型|变体)切换|加载(?:失败|错误)|扩展名|召唤|生成指令|模型文件|群系', part):
        return []
    # “做某个变种和它的动作”与“给某个变种做动作”分开判断。
    part = re.split(r'(?:和|与|以及|及|并|还有|、)(?=(?:给它|它的|其|配套|全套|一套|战斗|爆炸|添加|设计|制作|做)*(?:动作|动画|贴图|音效|特效|技能|行为))', part, maxsplit=1)[0]
    if TECHNICAL.search(part) and not re.search(r'建模|造型|灰模|轮廓|体型|不像|(?:做|设计|制作).{0,16}模型', part):
        return []
    form = BODY_ART.search(part)
    base = re.search(r'原版(?!的?(?:风|画风|像素|方块风|质感|校准|配色))|原模型|原生物|\bvanilla\b(?![ -]style)', part)
    family = FAMILY.search(part)
    mob = MC_MOB.search(part) or MOB_NAME.search(part)
    subject = mob or re.search(r'生物|动物|怪物|实体|一[只头匹]|\b(?:mob|creature)\b', part)
    create = re.search(r'制作|创建|设计|做(?:一[只头匹个]|个)?|添加|新增|改成|改为|\b(?:make|create|design)\b', part)
    tail = part[mob.end():] if mob else part
    if FLAT_ART.search(tail) or re.search(r'方块(?!风)|物品|武器|盔甲|护甲|帽子|装备|家具|工具|建筑|载具|机器|雕像|玩偶|手办|箱子|之星|刷怪蛋|数据模型', tail):
        return []
    if re.search(r'贴图|纹理|材质包|动画|动作|音效|声音|特效|粒子|技能|爆炸|半径|数值|伤害|行为|掉落|生成|刷怪|机制|寻路|配方|属性|攻击|翻译|怎么打|\bai\b', tail) and not re.search(r'建模|造型|灰模|模型[和与及、]|[和与及、]模型', tail):
        return []
    # 仅名称容许主题修饰；问题句、执行命令或“给某生物做另一件东西”不靠结尾猜任务。
    named = (mob and not tail.strip() and re.fullmatch(r'(?:minecraft|我的世界|mc)?\s*(?:[一-鿿]{0,5}|[a-z-]+ )', part[:mob.start()])
             and not re.search(r'介绍|解释|如何|怎么|什么|能否|哪|谁|对付|击杀|杀死|消灭|防止|找到|生成|寻找|攻击|禁止|关闭|传送', part))
    derived = family and (subject or base or family[0] in ('同族', '家族', '近亲') and form or
                          create and re.search(r'变种|亚种|(?:给|为).{1,12}(?:做|制作|设计).{0,12}变体', part))
    reference = base and (subject and (create or form) or re.search(r'原版的?模型|不像原版|(?:外形|轮廓|体型).{0,6}原版|(?:参考|参照|按照?|仿照|照着|基于)原版.{1,12}(?:做|设计|改成)|原版.{1,8}的.{1,8}版$', part))
    commissioned = (mob and create and create.start() < mob.start() and
                    re.match(r'\s*(?:$|[、和与及]|的?(?:生物|怪物|亚种|变种|变体|模组|boss))', tail))
    if derived or reference or mob and (named or form or commissioned):
        return list(dict.fromkeys(hit[0] for hit in (subject, base, family, form, create) if hit))
    return []


def asset_briefs(positive):
    """只返回有委托上下文支持的线索，自动提示和手动检索共用。"""
    result = visual_effects(positive)
    if cues := motion_cues(positive):
        result['motion_review'] = cues
    # “只借机制”等补充只约束紧邻的对象，不抹掉另一项建模委托。
    parts = re.split(r'[。；;!?！？\n]|[，,](?!\s*(?:但是?)?(?:只|仅)(?:借|参考|需|要|改|换|画|做))', positive.casefold())
    for part in parts:
        if cues := mob_family_cues(part.strip()):
            result['mob_family'] = list(dict.fromkeys([*result.get('mob_family', []), *cues]))
    # 混合委托只留确实有动作或形体要求的分句，不能用题材词替代。
    previous = ''
    project = None
    for part in asset_parts(positive.casefold()):
        if part == '。':
            previous = ''
            project = None
            continue
        project = re.search(r'blockbench|bbmodel', part) or project
        # 动作只作触发条件、模型只作特效载体时，不派发工程修改、装填或手臂任务。
        effect_only = (re.search(r'(?:播放|触发|加|生成|做|改|调整|制作).{0,6}(?:粒子(?!炮|枪|剑|刀|弓|弩|发射器|武器)|特效|\bvfx\b)|'
                                 r'(?:粒子|特效)(?:动画|配置)', part) and not
                       re.search(r'(?:模型|建模|动画|动作)[和与及、]|[和与及、](?:模型|建模|动画|动作)', part))
        if not effect_only and project and 'bb_io' not in result:
            operation = blockbench_io(part)
            if not operation and re.search(r'blockbench[ -]?mcp', part):
                operation = blockbench_io(previous)
            if operation:
                result['bb_io'] = [project[0], operation[0]]
        # 刃口等也可只为粒子提供方向；同句另有骨骼或动作委托时保留两项。
        if not re.search(r'粒子|特效|\bvfx\b', part) or re.search(r'骨骼约束|转腕|逆向运动学|(?<![a-z])ik(?![a-z])|(?:模型|动画|动作)[和与及、]|[和与及、](?:模型|动画|动作)', part):
            if cues := orientation_cues(part):
                result['orientation'] = list(dict.fromkeys([*result.get('orientation', []), *cues]))
        if not effect_only:
            ammo = loaded_ammo_cues(part)
            if ammo:
                result['loaded_ammo'] = list(dict.fromkeys([*result.get('loaded_ammo', []), *ammo]))
            if cues := held_motion_cues(part, previous, ammo):
                result['held_motion'] = list(dict.fromkeys([*result.get('held_motion', []), *cues]))
        # 只接续同一操作中的姿态或运动，不靠动作名推断有视觉故障。
        fault = RELATION_FAULT.search(part)
        follow = re.match(r'(?:在)?(?:移动|走动|转身|急停|转头|转动|换手|切换|起身)', part) or CROUCH.match(part)
        context = previous + '，' + part if previous and (follow or (fault and CROUCH.search(previous))) else part
        logic = re.search(r'伤害|配方|冷却|判定|消耗|按键|数值', context)
        if not FLAT_ART.search(context) and (not logic or re.search(r'画面|位置|朝向|方向|束芯|视觉|渲染', context)):
            anchor = re.search(r'枪[口管]|发射口|束[根芯]|射线|光束|投影|底座|黑洞|特效|光环|贴花|光斑|阴影|主手|副手|持物|握点|手臂|检视|机位|摄像头|镜头|视角', context)
            if not effect_only and (cues := player_pose_cues(context, fault)):
                result.setdefault('relation', cues)
            if anchor and fault:
                result.setdefault('relation', [anchor[0], fault[0]])
        previous = part
        # 工具是画面主体才查接点；工具提示、开发工具或只换色不重定形。
        icon = FLAT_ART.search(part)
        if not re.search(r'工具提示|工具栏|开发工具|编辑器|路径|注册|缺图|不显示|加载失败|翻译', part):
            tool = re.search(r'工具|握柄|柄[轴芯端]|[斜直弯长]柄|刃口|护手|剑|镐|斧|锄|铲|锹|锤|矛|长枪|刀|法杖|钓竿|鱼竿', part)
            base = re.search(r'原版(?!风|画风|像素风|质感)|原件|原图|沿用|已有|既有|原物品|图集', part)
            change = re.search(r'(?:更换|替换|换|改|调整)(?:颜?色|配色|材质)|染色|调色|色表|派生|paletted_permutations', part)
            if base and change and (tool or icon or re.search(r'物品|道具|图层|精灵', part)) and not re.search(r'实体|生物|模型|从零|原创|新轮廓|重画轮廓|改形', part):
                result['item_variant'] = [base[0], change[0]]
            elif icon and tool and not surface_edit(part):
                result['tool_icon'] = [icon[0], tool[0]]
            if icon and change and LOCAL_EDIT.search(part):
                result.setdefault('material', [change[0]])
            if (source := re.search(r'柄|握把|护手|刃面|木棍|背带|纹理|贴图', part)) and (
                    swap := re.search(r'(?:改成|替换成|换成|改为|换为).{0,12}(?:纹理|贴图|材质|柄|握把)', part)):
                result.setdefault('material', [source[0], swap[0]])
        # 只换颜色不改形；换成裁切薄片或同时改厚时仍须重新核对有效厚度。
        if surface_edit(part) and not re.search(r'厚度|厚薄|几何|裁边|裁切|裁出?轮廓|中空|(?:换成|改成|改为|改用|做成|制成).{0,12}(?:薄片|薄盒|扁片)', part):
            continue
        if (FLAT_ART.search(part) or re.search(r'粒子|特效|particles?|vfx', part)) and not re.search(r'建模|模型|薄盒|blockbench|bbmodel|\bmodels?\b', part):
            continue
        if thin := matches(part, {'thin_form': DOMAINS['thin_form']}):
            result['thin_form'] = list(dict.fromkeys([*result.get('thin_form', []), *thin['thin_form']]))
    flat = FLAT_ART.search(positive)
    flat_only = (flat or 'item_variant' in result) and not re.search(r'建模|模型|骨骼|动画|转腕|工作面|机械臂|约束|\bik\b|blockbench|bbmodel', positive, re.I)
    if flat_only:
        # “画个图标，刃口朝上”中的续句描述平面投影，不是骨骼定向。
        result.pop('orientation', None)
    art = flat or re.search(r'造型|贴图|纹理|建模|模型|动画|\b(?:model|texture|animation)s?\b', positive, re.I)
    draw = re.search(r'绘制|(?<!动)画一|(?<!动)画个|重画|\bdraw\b', positive, re.I)
    create = draw or re.search(r'制作|创作|设计|做一|做个|\b(?:design|create)\b', positive, re.I)
    local = LOCAL_EDIT.search(positive)
    troubleshooting = re.search(r'报错|缺图|不显示|看不见|加载失败|只写|仅写', positive)
    technical = TECHNICAL.search(positive)
    if not (technical or troubleshooting or flat_only):
        result.update(matches(positive, {'asset_review': DOMAINS['asset_review']}))
        if art and not local and (create or re.search(r'气质|气势|风格|建模', positive)):
            result.setdefault('asset_review', [art[0]])
    for part in re.split(r'[，。；,;\n]|[和与及](?=盛开|浅展|盘状|自然)', positive.casefold()):
        if re.search(r'铸造|铸铁|铸铜|金属|锻造|厚重|承压|浮雕|雕刻|机械|装甲|合成|配方|掉落|注册', part):
            continue
        result.update(matches(part, {'corolla': DOMAINS['corolla']}))
    if not (flat or technical or troubleshooting):
        # 接点、受力和形态返工各自匹配结构或问题线索。
        joint = matches(positive, {'attachment': DOMAINS['attachment']})
        shaping = re.search(r'建模|模型|造型|blockbench|bbmodel|\bmodel(?:s|ing)?\b', positive, re.I)
        if joint.get('attachment') == ['缠绕感'] and not (shaping or re.search('绳|藤|绑带|缆|线圈', positive)):
            joint.clear()
        if not local or re.search(r'位置|角度|朝向|接法|形状|造型|几何', positive):
            if joint and (shaping or 'vfx_space' not in result or joint['attachment'] != ['像纸片']):
                result.update(joint)
            elif shaping and (mount := re.search(r'附属件|连接处|(?:连接|衔接|过渡)(?:看起来|显得|很|太|有点|不够)?(?:突兀|生硬|不自然|自然度不足)|接合|铰接|折叠|拼接|镶嵌|缠绕|绕过背面|叶片|[花藤羽]杖', positive)):
                result['attachment'] = [mount[0]]
            if shaping or joint or matches(positive, {'thin_form': DOMAINS['thin_form']}):
                result.update(matches(positive, {'form_context': DOMAINS['form_context']}))
                if load := re.search(r'悬挂|提起|下垂|承重|受力|拉伸|挤压|生长|盆栽', positive):
                    result.setdefault('form_context', [load[0]])
    if not local and not troubleshooting:
        brief = flat if draw or not technical else None
        if not brief and create and not technical and not re.search(r'建模|模型|骨骼|动画|流程图|架构图|示意图|\bmodels?\b', positive, re.I):
            brief = re.search(r'贴图|纹理|\btextures?\b', positive, re.I) or draw
        if not brief and not re.search(r'代码|注册|接口|控制器|修复|优化|性能|兼容|移植|服务端|插件|配方', positive):
            brief = re.search(r'(?:做|制作|创作|开发|设计)(?:一个|个)?[^，。；,;\n]{1,24}模组', positive)
        if brief:
            result['one_sentence_art'] = [brief[0]]
    texture = re.search(r'显露面|漏画|断纹|贴图|纹理|材质|花纹|像素|色带|uv|textures?', positive, re.I)
    if texture and not flat:
        result.update(matches(positive, {'surface': DOMAINS['surface']}))
        motion = re.search(r'动作|动画|开合|伸缩|翻转|animations?', positive, re.I)
        if motion and re.search(r'建模|模型|骨骼|blockbench|bbmodel|\bmodel\b', positive, re.I):
            result.setdefault('surface', [texture[0], motion[0]])
    if flat or re.search(r'静态|雕像|只画|只改贴图|插件管理|插件安装|工具注册|工具列表|加载失败|模型切换|\b(?:dsh|hook)\b', positive, re.I):
        return result
    subject = re.search(r'生物(?!群系)|动物|怪物|坐骑|宠物|成[年体]|幼[年体崽]|一[只头匹]|\b(?:creature|mob|animal|juvenile)\b', positive, re.I)
    production = re.search(r'建模|模型|生物制作|(?:整套|成套|全套|基础)动[作画]|\bmodel(?:ing)?\b', positive, re.I)
    if not production and re.search(r'注册|控制器|接口|报错|配方|音效|寻路|掉落', positive):
        return result
    if not subject and not re.search(r'机器|设备|方块|载具|物品|建筑', positive):
        subject = re.search(r'一条(?=.{1,20}动[作画])', positive)
    commission = production or re.search(r'制作|设计|创建|做一|动画|动作|成[年体].*幼|幼.*成[年体]|blockbench|bbmodel|animations?', positive, re.I)
    if subject and commission and (production or not re.search(r'成[年体].*幼|幼.*成[年体]', positive)):
        result['creature_art'] = [subject[0], commission[0]]
    return result


def inventory_regions(text):
    # 按提及的区域排除数据来源和隐藏项，不让一个分句否决另一个仍可见的区域。
    region = r'(?:玩家的?)?(?:背包|物品栏|快捷栏|热栏|库存)'
    metric = r'(?:总数|数量|计数|余量|名称|(?:剩余|可用|空闲)(?:空间|容量))'
    visible = []
    for part in re.split(r'[，。；,;\n]|同时|以及|并且?', text.casefold()):
        if re.search(r'(?<![a-z])hud(?![a-z])|抬头显示', part) and not re.search('容器|菜单|container|menu', part):
            continue
        part = re.sub(r'(?:机器|设备|容器|箱子|方块|宠物|载具)的?物品栏', ' ', part)
        part = re.sub(rf'(?:不显示|不展示|不画|隐藏)(?:实际)?{region}(?!(?:槽位|格子|槽区|区)?提示)(?:槽位|格子|槽区|区)?', ' ', part)
        # “背包的槽位和物品数量”同时要求可见槽位，统计修饰语不能跨过它。
        part = re.sub(rf'{region}(?:[中里内的][^槽格栏区和与、]{{0,12}}?)?{metric}', ' ', part)
        visible.append(re.sub(r'(?<![a-z])player[ _]+inventory(?![a-z])', 'playerinventory', part))
    return matches(' '.join(visible), {'inventory_ui': DOMAINS['inventory_ui']})


# 排除“合成感应器”等实际合成动作，保留同句的其他配方线索。
SYNTHETIC_TONE = re.compile(r'合成感(?!应|知)')
SOUND_SYNTHESIS = re.compile(r'合成(?=(?:的)?(?:音效|音频|声音|提示音|声效))|(?<=音效)合成|(?<=音频)合成|(?<=声音)合成')
RUBBER_TWANG = r'弹橡皮筋|橡皮筋(?:弹(?!力|性)响?|味|音效|声)'
SOUND_SEARCH = re.compile(r'(?:上网|网上|联网)(?:搜(?:索)?|找|查找)|(?:搜(?:索)?|找)(?!不到).{0,18}(?:素材|录音|采样)')
SOUND_REPLACE = re.compile(r'补(?:个|一|上|齐|充)|替换|换掉|换个|重做')
SOUND_LISTEN = re.compile(r'听一下|听听|验收|审查|审核|审听|测听|试听|听评|盲听|\breview\b')
SOUND_IMPRESSION = re.compile(rf'{RUBBER_TWANG}|电子音|像发动机|弹拨感|拨弦感')
SOUND_LOOKUP = re.compile(rf'(?:(?:minecraft|mc|我的世界|音效|声音|音色|听感|误听|共用声源|旁通|{SOUND_IMPRESSION.pattern})[\s、，,]*)+', re.I)
SOUND_REVIEW = re.compile(
    rf'听一下|听听|{RUBBER_TWANG}|'
    r'(?:怎么|又|还|总是|老是|全|都)+(?:听着|听起来)?(?:变成|成了|像(?!素)|是(?=.{0,8}(?:音|声|弹拨|拨弦|橡皮筋|发动机)))|弹拨感|拨弦感|'
    r'试听|听评|盲听|听感|爆音|削波|刺耳|糊成|听不清|盖住|遮蔽|接缝|相消|破音|音画不同步|单薄|太薄|塑料感|听起来|'
    r'听不(?:太)?出|误听|(?:没(?:有)?|缺(?:少|乏)?)(?:力度|重量感?|低音|低频|材质感|距离感|空间感)|'
    rf'{SYNTHETIC_TONE.pattern}|(?:回声|混响)太(?:大|重|强|长)|(?:和|跟|与)画面不(?:符|搭|合|匹配|协调)|'
    r'同质化|听着像|听上去|不好听|听着不对|太闷|太尖|(?:声|声音|音效|音色|音频|声效|提示音)的?像素感太强|'
    r'(?:尾音|结尾|收尾)(?:怎么|太|直接|突然|就)*(?:生硬|没声|断掉|消失)')
SOUND_SIMILARITY = r'(?:全都?|都)?(?:像(?=[^素\s，。；！？])|太像|一样|一模一样|分不清|太怪)'
SOUND_EDIT = re.compile(r'调(?!用)|修改?|改|优化|缩短|延长|增强|减弱|重做')
SOUND_DESCRIPTION = re.compile(rf'(?:但是?|可是|不过)?(?:有点?|很)?(?:{SOUND_REVIEW.pattern}|听着|结尾|收尾|尾音|像(?!素))')
SOUND_SOURCE = re.compile(r'[一-鿿]?(?![无静噪的])[一-鿿]声|[一-鿿]响(?<!影响)')


def sound_parts(text):
    """保留紧跟声源的省略主语听感；遇到新对象、接入动作或句号即分开。"""
    text = re.sub(r'[，,]\s*', lambda m: ' ' if SOUND_DESCRIPTION.match(text, m.end()) else m[0], text)
    return re.split(r'[，。；,;!！?？\n]|并且?(?=在|接入|注册|播放|调用|触发|添加|实现|设置)', text)


LAND_FEATURE = r'地形|地貌|地标|群系|山[峰脉地群坡谷]|高山|高原|丘陵|台地|峡谷|平原|森林|湖泊|河流|沙漠|绿洲|礁|洞穴|遗迹|村庄|地牢|建筑|结构'
DECORATION = r'装饰|藤[蔓条]|植被|花草|野花|灌木|水草|蘑菇|[冰石]锥|钟乳石|石笋|垂挂|挂点|簇生|挂藤|地衣|苔藓|树根|落叶'
WEAK_GENERATION = {'自然生成', '生成高度', '生成频率', '生成密度'}

# 同一任务内同时命中对象和关系。使用原话作检索线索，范围标签仅定位经验卡。
RESULT_CUES = {
    'passage': (r'楼梯|木梯|台阶|阶梯|斜井|坡道|斜坡|梯井|桥洞|门洞|入口|通道|走廊|隧道|矿洞|地道|转角|横梁|门槛|地牢|跨阶',
                r'卡头|碰头|撞头|卡住|卡在|堵住|[进出上下过走]不[去来了动通]|走不进|无法通过|通行|净空|实走|走通'),
    'connections': (r'栅栏|护栏|围栏|栏杆|墙体|石墙|玻璃板|铁栏杆|管道|管线|电缆|围墙',
                    r'没(?:有)?连|不连|连不|连接方向|断开(?!连接)|断了|断口|断成|只[剩有].{0,6}柱|邻接|邻居更新|连接状态'),
    'cavity': (r'洞穴|洞壁|洞口|山腹|洞腔|洞群|洞窟|山体|岩洞|溶洞',
               r'竖井|直壁|笔直|垂直|贯穿|上下对齐|重合|连续空段|直上直下|重复轮廓'),
    'intercept': (r'冲锋|俯冲|突进|扑击|冲撞|飞扑|追击|投射物|炮弹|箭矢|射出的箭|飞弹|拦截',
                  r'横移|移动目标|走位|疾跑|变向|躲不?[开过避]|预判|提前量|掠过|穿过|穿透|漏[判击]|擦边|扫掠|撞不到'),
    'payload': (r'转盘|转环|圆盘|传送带|输送带|托盘|货架|展架|挂架|货舱|料槽|槽位|逐槽|每格|[多各两三四五六七八九十\d]格|公转|随.{1,12}旋转',
                r'物品|货物|货箱|货载|载物|工件|原料|材料|燃料|矿物|展示物|货品',
                r'只(?:能)?[看画]|只出现|显示|展示|渲染|跟[随着]|随动|一起[转动]|绕转|公转|自转|旋转|朝向镜头|交接|入仓|出料|悬浮|漂移'),
    'payout': (r'取出|取走|取货|部分领取|快捷转移|快速转移|结果槽|产出槽|输出槽|出炉|提取',
               r'经验|奖励|领奖|统计|成就|清账|重复[领发]|漏发|多发|少发|实收|部分|只拿|满包|余量|鼠标栈|光标栈'),
}


SCENE_MEDIA = re.compile(r'图标|贴图|壁画|音效|声音|音频|提示音|开箱声|翻译|字幕|着色器|粒子|注册名|文件|(?:资源|奖励表|战利品表|配置)路径')
SCENE_SPLIT = re.compile(r'[，。；,;！？!?\n]|(?:并且?|同时|以及|和)(?=修复|修改|检查|调整|更新|添加|制作|重做|设计|绘制)')


# 粒子和模型可能正是对照证据，不能套用玩法故障的媒介排除。
def overlay_cues(text):
    # 去掉无关的对照分句，保留“原版正常，另一类不显示”这类跨分句关系。
    for sentence in re.split(r'[。；;！？!?\n]', text.casefold()):
        part = '，'.join(clause for clause in re.split(r'[，,]|(?:同时|另外|并且)(?=修复|检查|修改)', sentence)
                        if not re.search(r'hud|屏幕边缘|界面|物品栏|菜单|图标|(?:只|仅)(?:做|要|改|调整|制作).{0,20}粒子', clause))
        if alias := next((cue for cue in DOMAINS['entity_overlay'].split() if cue in part), None):
            return [alias]
        for subject, symptom in (
            (r'附加层|附着层|覆盖层|georenderlayer', r'[没未不](?:有)?(?:走|触发|执行|调用|显示)|缺失|消失|错位|串姿|重复提交'),
            (r'原版.{0,6}(?:正常|可见|有显示)', r'(?:模组生物|自定义实体|模组实体|geo(?:模型|实体)|geckolib).{0,12}(?:不显示|看不见|没(?:有)?显示|缺层)'),
            (r'冻住|受冻|冰封|石化|状态生效', r'(?:只[有剩]|仅有|只(?:能)?看[见到])粒子'),
            (r'冰壳|霜纹|贴面|石化层|贴身护盾|实体外壳|模型外壳|(?:甲片|骨骼|模型|生物|实体|geckolib).{0,8}(?:护盾|铜锈|石化)',
             r'漂移|错位|串姿|漏面|闪烁|不显示|消失|不跟随|只在部分|缺层|缺失|没(?:有|画出)(?:冰壳|霜纹|外壳|贴面|石化层|护盾)'),
        ):
            if (a := re.search(subject, part)) and (b := re.search(symptom, part)):
                return [a[0], b[0]]
    return []


def result_scenarios(text):
    """把无主语结果短句接回前项；表现正常只是对照，不应遮掉后面的故障。"""
    result = {}
    text = re.sub(r'[，,]\s*(?=(?:玩家|坐骑|转角|物品|货物|经验|奖励|结果|仍然|总是|但是|却|但)?(?:[进出上下过走]不|卡头|卡住|撞头|没连|连不|只剩|只显示|不动|没跟|重复|会重复|穿过|穿透|不扣血|打不中|没伤害|躲不))', ' ', text)
    text = re.sub(r'[，,]\s*(?=(?:只|仅)(?:需|要)?(?:改|调整|修改|换|做)\s*(?:提示|文案|颜色|贴图|材质|图标|模型|音效|声音|伤害|倍率|配方|冷却))', ' ', text)
    for part in SCENE_SPLIT.split(text):
        if re.search(r'(?:只|仅)(?:需|要)?(?:改|调整|修改|换|做).{0,32}(?:颜色|材质|模型|文案|伤害(?:数值|值)?$|倍率|配方|总数|汇总|冷却)|(?:更?换|调整|修改)个?(?:颜色|配色|材质)', part):
            continue
        contrast = re.split(r'但是?|却|仍然', part)[-1]
        if SCENE_MEDIA.search(contrast):
            continue
        for domain, patterns in RESULT_CUES.items():
            if domain == 'payload':
                if re.search(r'物品栏|背包|界面|菜单|汇总|总数|仅?显示.{0,6}数量', part):
                    continue
            elif re.search(r'特效|动画|模型', contrast):
                continue
            if alias := next((a for a in DOMAINS[domain].split() if a in part), None):
                result[domain] = [alias]
            else:
                cues = [m[0] for pattern in patterns if (m := re.search(pattern, part))]
                if len(cues) == len(patterns):
                    result[domain] = list(dict.fromkeys(cues))
    return result


def world_scenarios(text):
    """按同一分句中的场景和玩家结果匹配，避免将图标题材、纯配置当作玩法。"""
    result = {}
    text = re.sub(r'[，,]\s*(?=(?:从)?(?:出生点|起点|玩家视角)|探索时|没(?:有)?空间|太小|看不见|遇不到|找不到|难找|无法躲避|太密|太多|太陡|缓升)', ' ', text)
    for part in SCENE_SPLIT.split(text):
        if '模型' in part or SCENE_MEDIA.search(part):
            continue
        land = re.search(LAND_FEATURE, part)
        search = re.search(r'探索|遇到|遇不|找不到|难找|没(?:有)?看到|看不到|看不见|罕见|太少|多远|视距|可见距离|命中率|连片|取样|采样|可遇性|(?:地形|地貌|地标|群系)分布', part)
        if land and search:
            result['discovery'] = [land[0], search[0]]
        slope = re.search(r'缓坡|太陡|坡度|缓升|平缓|宽阔|台面宽度|坡坎|纵断面|横断面|四邻高差', part)
        if land and slope:
            result['slope'] = [land[0], slope[0]]
        natural = re.search(r'矿洞|洞[顶壁穴窟里中]|林下|地下|丛林|天然|自然生成|世界生成|自然装饰|地表|(?:森林|草原|山谷|沙漠|沼泽)[里中]', part)
        density = re.search(r'太多|过多|太密|过密|太稀|密度|减半|砍掉一半|覆盖率|根数|生成频率|太长|太短|单体长度|只缩短', part)
        if natural and density and not re.search(r'手放|手摆|玩家放|特效|技能|攻击|刷怪|怪物|敌人', part):
            decor = re.search(DECORATION, part)
            if decor:
                result['decoration'] = [natural[0], decor[0], density[0]]
        room = re.search(r'试炼|地牢|副本|遗迹|神殿|要塞|迷宫|墓穴|战斗[房厅区]|竞技场|刷怪笼|宝藏箱|宝箱|宝库', part)
        if room and not re.search(r'(?:只|仅).*(?:概率|权重|抽数|掉落率|路径|解码)', part):
            actions = re.findall(r'大厅|太小|空间|站位|躲避|撤退|回路|可达|打怪|刷怪笼|刷怪|出怪|敌群|怪物|宝藏?箱|箱子|宝库|奖励|取物|打不开|开箱|领奖|通关|续建', part)
            if any(action not in room[0] for action in actions):
                result['encounter'] = list(dict.fromkeys([room[0], *actions]))
    return result


def action_briefs(positive, excluded):
    """从用途补查传力和传播；提示候选，不替作者选择动作或媒介。"""
    result = {}
    no_motion = re.search(r'动画|动作|手臂|持物|animation', excluded, re.I)
    no_effect = re.search(r'特效|粒子|vfx|particle', excluded, re.I)
    for sentence in re.split(r'[。；;!?！？\n]', positive.casefold()):
        # 不让独立的配音、数值等分句屏蔽同题中的动作。
        part = '，'.join(p for p in re.split(r'[，,]', sentence) if not re.search(
            r'配方|掉落|翻译|贴图|图标|音效|声音|字幕|指令|日志|配置|冷却|倍率|数值|判定|半径|伤害|概率|注册|报错|崩溃|服务端|同步包', p) or re.search(
            r'动作|动画|画面|特效|粒子|(?:做|新增|添加|实现|设计).{0,5}(?:一把|一柄|一件|一个|一只|一头)', p))
        if not part or FLAT_ART.search(part) or re.search(r'静态|(?:只|仅)(?:改|要|做|调整)?(?:模型(?!动画)|造型|外观|逻辑|属性|机制|伤害|判定|数值|音效|声音|配方|翻译|冷却)', part):
            continue
        actor, player = motion_actor(part)
        other_actor = not player and (OTHER_ACTOR.search(actor) or re.search(r'巨人|首领|boss|炮台|发射器', actor))
        effect_only = re.search(r'(?:只|仅)(?:要|改|做|加)(?:粒子|特效)', part) or (not re.search(
            r'动作和|动画和|[与和及、](?:动画|动作)|(?:新增|添加|制作|做|实现|设计|加)(?:一把|一柄|一件|一个|一只|一头)', part) and re.search(
            r'(?:制作|做|加|配|调整)(?:点|个|上|一下)?(?:粒子|特效)|(?:施法|挥击|发射)(?:时|的)?(?:特效|粒子)', part))
        animate = not no_motion and not effect_only
        tool = re.search(r'法杖|魔杖|权杖|长杖|战锤|大锤|巨锤|长柄锤|长枪|长矛|回旋镖|大剑|巨剑|镰刀|手持|手里|握住|(?:一把|一柄|挥动|挥舞|挥出|甩出).{0,10}[剑杖锤刀斧弓弩枪矛]', part)
        implement = re.search(r'锄头|[铁石木金钻]锄|铁锹|镐子|铁镐|锤子|斧头|镰刀|鞭子|长鞭|软鞭|皮鞭|链锤|步枪|手枪|霰弹枪|冲锋枪|枪械|弩弓|挥[剑刀斧锄鞭镐]|甩鞭|举枪|端枪|开枪', part)
        tool = tool or implement or re.search(r'拔刀|拔剑|收刀|收剑', part)
        swing = re.search(r'挥[击动舞出扫砍剑刀斧锄鞭镐]|甩[动出开]?|抡起|横扫|劈砍|斩击|砸地|重砸|跃砸|猛击|投掷|掷出|拔刀|抽打|鞭打|翻地|耕地|锄地|劈柴|挖掘|砍树|扔出|扔石头', part)
        flight_only = re.search(r'(?:只|仅)(?:做|改|调整|要)?(?:飞行|离手后|脱手后|弹道|抛物线)|(?:离手后|脱手后).{0,12}(?:飞行|弹道|自旋|抛物线)|投掷物', part) and not re.search(r'离手前|出手前|从蓄力|抛出到|投掷到|玩家投掷动作|投掷(?:长矛|标枪|飞斧|手雷|三叉戟)[，,]|(?:投掷|掷出|扔出).{0,8}[，,].{0,4}离手后', part)
        player_motion = animate and not other_actor and not flight_only
        if player_motion:
            handling = re.search(r'举枪|端枪|开枪|拉栓|上膛|换弹|开火|射击|复瞄|后坐|瞄准|拔剑|收剑|收刀', part)
            throwing = re.search(r'投掷动作|投掷动画|投掷(?:长矛|标枪|飞斧|石头|手雷|三叉戟)|扔石头|掷出|扔出', part)
            if throwing or (handling and tool and not re.search(r'(?:只|仅).*(?:枪机|滑套|扳机)', part)):
                result['held_motion'] = [(throwing or handling)[0]]
        use = swing or re.search(r'施法|蓄力|发射|喷射|射出|放出|释放|持续放|引导|召唤', part)
        burst = re.search(r'炸开|炸出|炸裂|爆裂|爆开|迸裂|崩裂|爆炸|引爆|爆破|喷发|碎开|破壳而出|破(?:碎|裂|掉|的时候)', part)
        visible = re.search(r'动画|动作|画面|表现|像平移|挥不动', part)
        effect = re.search(r'粒子|特效|碎片|碎屑|碎石|电弧|烟雾|光环|光束|射线|冰束|火柱|冲击波', part)
        create = re.search(r'做|制作|实现|新增|添加|设计|加个|加入|加一|右键|长按', part)
        if player_motion and not re.search(r'徒手|空手|裸手|赤手', positive) and (arm_cast := re.search(r'甩(?:动|起|出)?手?臂.{0,8}施法|施法.{0,8}甩手?臂|手腕.{0,6}代替手臂', part)):
            result['held_motion'] = [arm_cast[0]]
        if tool and use and animate and (visible or create or swing):
            if player_motion:
                result['held_motion'] = [tool[0], use[0]]
            if not re.search(r'稳持|保持不动|静止|匀速', part):
                result['vfx_timing'] = [use[0]]
        if swing and animate and (visible or other_actor or re.search(r'太轻|慢半拍', part)):
            result['vfx_timing'] = [swing[0]]
        if animate:
            for domain, subject, action in (
                ('stroke', r'冲床|压头|车床|锻压机|活塞', r'压平|抬起|抬到|压下|回程|切削'),
                ('propulsion', r'游动|游泳|游起来|游过|潜游', r'转弯|摆动|传到|扭动|摆尾|尾鳍'),
                ('locomotion', r'脚|足|蹄|爪', r'打滑|滑动|踩空|走跑|着地'),
                ('held_motion', r'副手|主手|左手|右手|掌心', r'拉满|离弦|脱柄|拉弦'),
                ('response', r'挂在|挂件|悬挂|吊坠', r'晃动|跟着晃|摆动|晃荡'),
                ('easing', r'上下浮动|上下起伏|来回摆动', r'换向|折返|停顿|生硬'),
            ):
                if domain == 'held_motion' and other_actor:
                    continue
                if (a := re.search(subject, part)) and (b := re.search(action, part)):
                    result[domain] = [a[0], b[0]]
        if not no_effect and (fog := re.search(r'雾气|烟雾|云雾|的雾', part)) and (flow := re.search(r'翻卷|往[里外]卷|涌出|翻涌', part)):
            result['vfx_volume'] = [fog[0], flow[0]]
        if burst and animate and visible:
            result['vfx_timing'] = [burst[0]]
        if not no_effect and burst and (effect or re.search(r'召唤|现身|出现|从中|向外|冲出|飞出|四散', part)):
            result['vfx_timing'] = [burst[0]]
            result['particle'] = [burst[0]]
        elif not no_effect and effect and use and tool and create:
            result['particle'] = [effect[0]]
    return result


def analyze(prompt):
    prompt = prompt[:8192]
    excluded = ' '.join(EXCLUDE.findall(prompt))
    positive = re.sub(r'([构创搭新])建(?=模组|模块)', r'\1建 ', EXCLUDE.sub(' ', prompt))
    text = normalize(positive) + ' ' + positive.casefold().replace('方块实体', 'blockentity')
    direct = matches(SOUND_SYNTHESIS.sub(' ', SYNTHETIC_TONE.sub(' ', text)), DOMAINS)
    for domain in (*RESULT_CUES, 'entity_overlay'):
        direct.pop(domain, None)
    direct.update(result_scenarios(positive))
    if cues := overlay_cues(positive):
        direct['entity_overlay'] = cues
    direct.update(world_scenarios(positive))
    if SOUND_LOOKUP.fullmatch(positive.strip()) and (impressions := SOUND_IMPRESSION.findall(positive)):
        direct.setdefault('sound', []).extend(impressions)
    # “给齿轮配咬合声”有听觉委托；“无声”“声明”“生成噪声贴图”则没有。
    for part in sound_parts(positive):
        if any(cue.search(part) for cue in (SOUND_REVIEW, SOUND_LISTEN, SOUND_EDIT, SOUND_SEARCH, SOUND_REPLACE)) or re.search(r'设计|制作|做|创作|合成|配(?!置|方|色)|声\s*'+SOUND_SIMILARITY, part):
            for match in SOUND_SOURCE.finditer(part):
                tail = part[match.end():]
                if tail and not (re.match(r'完全|变体|素材|里有|中有|怎么样|是否|[的和与、并太听没缺都像\s]', tail) or SOUND_DESCRIPTION.match(tail)):
                    continue
                if match[0].endswith('声') and re.match(r'像(?:和|与|宽度|位置|偏|居中|调|设|$)', tail):
                    continue
                if match[0] not in direct.setdefault('sound', []):
                    direct['sound'].append(match[0])
    direct.pop('inventory_ui', None)
    if set(direct.get('gui', ())) - {'进度条'}:
        direct.update(inventory_regions(positive))
    # 对象与动作共同限定短句语境，辅助词不重复计分。
    explicit_game = re.search(r'minecraft|我的世界|(?<![a-z0-9_])mc(?![a-z0-9_])', positive, re.I)
    scoped_brief = explicit_game and len(independent_terms(t for hits in direct.values() for t in hits)) >= 2
    for domain in (*BRIEF_DOMAINS.values(), 'thin_form', 'held_motion'):
        direct.pop(domain, None)
    briefs = asset_briefs(positive)
    direct.update(briefs)
    if 'mob_family' in briefs and direct.get('api') == ['扩展'] and not TECHNICAL.search(positive):
        direct.pop('api')
    if 'tool_icon' in briefs and direct.get('interaction') == ['朝向'] and '方块' not in positive:
        direct.pop('interaction')
    if 'orientation' in briefs:
        if direct.get('interaction') == ['朝向'] and all(
                '方块' not in part and (orientation_cues(part) or POINT_ONLY.search(part))
                for part in asset_parts(positive.casefold()) if '朝向' in part):
            direct.pop('interaction')
        # “做 IK，只验位置”中前一分句提供的是方法，不额外要求定向。
        if set(briefs['orientation']) <= {'ik', '骨骼约束', '逆向运动学'} and POINT_ONLY.search(positive):
            direct.pop('orientation')
    if 'bb_io' in briefs:
        if direct.get('mixin') == ['拦截'] and re.search(r'宿主拦截|拦截写入|写入.{0,3}拦截|blockbench\s*mcp\s*被拦截', positive, re.I):
            direct.pop('mixin')
        if direct.get('save') == ['保存'] and not re.search(r'保存(?!\s*(?:工程|[^，。；,;\n]*?bbmodel))', positive, re.I):
            direct.pop('save')
    intents = list(matches(text, INTENTS))
    # 排除骨骼和按键映射，保留 Yarn 等独立迁移线索。
    if direct.get('migration') == ['映射'] and all(
            re.search(r'手臂|双臂|映射臂|预览臂|左右臂|真手|[左右双]手|键位|按键', part) and not re.search(r'版本|旧版|新版|混淆|类名|方法名|\bapi\b', part, re.I)
            for part in re.split(r'[，。；,;\n]', positive) if '映射' in part):
        direct.pop('migration')
        intents.remove('migrate')
    if 'held_motion' in briefs and direct.get('proportions') == ['灰模'] and all(
            re.search('手臂映射|映射(?:用的?)?手臂|映射臂|预览臂|预览手臂', part)
            for part in asset_parts(positive) if '灰模' in part):
        direct.pop('proportions')
    if 'vfx_light' in direct and direct.get('energy') == ['能量'] and not re.search(
            r'容量|消耗|能耗|上限|储能|传输|同步|扣除|配方|接口|逻辑|数值', positive):
        direct.pop('energy')
    if direct.get('ai') == ['行为'] and not re.search(r'行为(?!不变|等价|保持|未变|无变化)|生物|怪物|实体|寻路', positive):
        direct.pop('ai')
    if 'rename' in direct and direct.get('architecture') == ['重构'] and '等价重构' in positive:
        direct.pop('architecture')
    for clause in re.split(r'[，。；,;\n]', positive):
        if (key := EXTERNAL_KEY.search(clause)) and re.search(r'改|更名|重命名|迁移|替换|rename|migrate', clause, re.I):
            direct.setdefault('rename', [key[0]])
    # 复测脚本的保存不涉及世界存盘；单元测试或服务端回归入口不推出客户端需求。
    if direct.get('save') == ['保存'] and re.search(r'保存[^，。；,;\n]{0,16}(?:脚本|测试|回归入口|回归场景)', positive):
        direct.pop('save')
    if 'test' in direct and (trigger := re.search(r'(?:在|进入?)?游戏[里中内](?:实际|快速)?(?:验收|验证|测试|复测|实测)|真实(?:玩家)?输入|实际按键|玩家操作链路|\bin[- ]game test', positive, re.I)):
        direct.setdefault('ingame_regression', [trigger[0]])
    # runClient 与启动或实测需求同时出现时才准备测试端。
    if 'runclient' in direct.get('build', ()) and re.search(r'离屏|隐藏窗口|启动|实测|验收|offscreen', text):
        direct.setdefault('client_setup', ['runclient'])
    if direct.keys() & {'client_setup', 'ingame_regression'} and 'diagnose' not in intents:
        # 移除测试端名称附带的泛词。
        for key, incidental in [('test', {'测试', '验收', '回归', '复测', '回归入口', '回归场景', '验证'}), ('side', {'客户端', 'client'}), ('build', {'runclient'})]:
            if key in direct and set(direct[key]) <= incidental:
                direct.pop(key)
    if direct.keys() & MEDIA_DOMAINS and set(direct.get('test', ())) <= {'验收', '测试', '验证'}:
        direct.pop('test', None)
    if direct.keys() & {'shader', 'vfx_review'} and direct.get('clipping') == ['穿帮'] and '模型穿帮' not in positive:
        direct.pop('clipping')
    if FLAT_ART.search(positive) and ('one_sentence_art' in briefs or 'material' in direct):
        # 图标题材只在其他分句另有需求时参与玩法匹配。
        other_clauses = ' '.join(s for s in re.split(r'[，。；,;\n]', positive) if not FLAT_ART.search(s))
        for domain, nouns in (('item', {'物品', '道具', 'item'}), ('storage', {'背包', '箱子'})):
            if domain in direct and set(direct[domain]) <= nouns and not any(t in other_clauses for t in direct[domain]):
                direct.pop(domain)
    negative = matches(normalize(excluded) + ' ' + excluded.casefold(), DOMAINS).keys() - direct.keys()
    if re.search('(?:exception|error)\\b', text) and 'diagnose' not in intents:
        intents.append('diagnose')
    if direct.get('crash') == ['退出'] and '退出游戏' in positive:
        direct.pop('crash')
    if direct.get('machine') == ['机器'] and (not re.search('机器(?!人)', positive) or
            (re.search('机器(?:的)?(?:菜单|面板|界面)', positive) and not re.search(r'启停|运行|工作|生产|工序|进度|电量', positive))):
        direct.pop('machine')
    if 'entity' in direct and (following := re.search(r'跟随|跟着|追踪主人', positive)):
        direct.setdefault('ai', [following[0]])
    if 'storage' in direct and set(direct['storage']) <= {'箱子', 'chest', '容器'} and (
            reward := re.search(r'概率|随机奖励|抽取|战利品|奖励池|\bloot\b', positive, re.I)):
        direct.setdefault('loot', [*direct['storage'], reward[0]])
        direct.pop('storage')
    if 'recipe' in direct and (members := re.search(r'(?:其他|别的|多个|不同)模组.{0,16}(?:提供|材料|原料|通用|兼容)|(?:不想|不要|不用|别)(?:逐个|一个个|挨个)列', prompt)):
        direct.setdefault('tag', [members[0]])
    if direct.get('gui') == ['面板'] and 'paint' in direct and not re.search(r'菜单|显示|数据|按钮', positive):
        direct.pop('gui')
    if direct.get('registry') == ['注册'] and '动画控制器' in positive and '注册表' not in positive:
        direct.pop('registry')
    if direct.get('api') == ['接口'] and direct.keys() & {'energy', 'storage'}:
        direct.pop('api')
    if direct.get('interaction') == ['点击'] and 'gui' in direct:
        direct.pop('interaction')
    if late := re.search(r'\b(?:join(?:ed|ing)? late|late join(?:er|ers)?|on reconnect)\b|晚加入|中途加入', positive, re.I):
        direct.setdefault('sync', [late[0]])
    if 'machine' in direct and (resume := re.search(r'保留|恢复|暂停|保存|重启|断点|重进', positive)):
        direct.setdefault('save', [resume[0]])
    if 'storage' in direct and re.search(r'(?:只读|只显示|显示|查看|观察|展示).{0,6}(?:库存|容器|背包)', positive) and not re.search(r'转移|取出|放入|交换|移入|存取', positive):
        direct.pop('storage')
    if direct.get('stroke') == ['加工进度'] and not re.search(r'动画|动作|运动|行程|姿态|模型', positive) and (
            'energy' in direct or re.search('保留|清零|存档|保存|暂停|断线|同步|结算|重启|恢复|重置|消耗', positive)):
        direct.pop('stroke')
    if direct.get('worldgen') == ['维度'] and not re.search(r'生成|创建|新增|添加|地形', positive):
        direct.pop('worldgen')
    # “生成频率”也用于粒子和刷怪；只有地貌或放置对象提供证据才召回地形量测。
    if WEAK_GENERATION.intersection(direct.get('worldgen', ())):
        # 剔除只交代生成地点的地名，保留真正接受频率调整的地物。
        supported = set()
        for part in re.split(r'[，。；,;！？!?\n]', positive):
            subject = re.sub(rf'(?:{LAND_FEATURE}|树林)(?:群系)?(?:中|里|内|附近|周围)的?', '', part)
            if re.search(rf'{LAND_FEATURE}|{DECORATION}|世界生成|地物|矿[物石脉团床]|岩层|池塘|树林|树木', subject):
                supported.update(t for t in WEAK_GENERATION if t in subject)
        direct['worldgen'] = [t for t in direct['worldgen'] if t not in WEAK_GENERATION or t in supported]
        if not direct['worldgen']:
            direct.pop('worldgen')
    if 'side' in direct and 'diagnose' in intents and re.search(r'classnotfound|noclassdef|类加载', text):
        # 界面类的加载错误按逻辑侧问题排查。
        direct.pop('gui', None)
        direct.pop('inventory_ui', None)
        direct.pop('crash', None)
        direct['side'] = [t for t in direct['side'] if t.endswith(('exception', 'error')) or t == '类加载'] or direct['side']
    if direct.get('item') == ['item'] and re.search(r'\bitem\.[\w.-]+', positive) and 'resource' in direct:
        direct.pop('item')
    if 'render' in direct and not re.search(r'存储|属性|组件|数量|交互|注册|放置', positive):
        for key in ('item', 'block'):
            direct.pop(key, None)
    if direct.get('side') == ['client'] and 'runclient' in text and not re.search(r'\bclient\b', positive, re.I):
        direct.pop('side')
    if 'tag' in direct and re.search(r'数据包|data pack|datapack', positive, re.I):
        direct.pop('datagen', None)
    if cmd := re.search(r'(?<![a-z0-9_./])/[a-z][\w.-]*(?=\s+\w+)', positive, re.I):
        direct.setdefault('command', [cmd[0]])
    if 'effect' not in direct and (status := re.search(r'(?:减速|加速|中毒|虚弱|抗性)(?=效果|状态|\s*[一二三四五六七八九十百\d]+\s*秒)', positive)):
        direct['effect'] = [status[0]]
    if 'vfx_timing' in direct and re.search(r'伤害|数值|判定|倍率|消耗|冷却', positive) and not re.search(
            r'动画|表现|打击感|节奏|\banimations?\b', positive, re.I):
        direct.pop('vfx_timing')
    if 'machine' in direct and 'storage' in direct:
        direct.pop('item', None)
    if 'datagen' in direct and 'build' in direct and direct['build'] == ['gradle']:
        direct.pop('build')
    # 动作名也可能是事件、属性或音效的触发条件，不能用它自己证明有动画委托。
    visual = (FLAT_ART.search(positive) or 'material' in briefs or
              direct.keys() & {'model', 'animation', 'render', 'creature_art', 'mob_family', 'one_sentence_art', 'tool_icon', 'item_variant', 'particle', 'shader', 'paint', 'density'})
    other = direct.keys() & {'item', 'gui', 'loot', 'recipe', 'effect', 'sync', 'ai', 'sound', 'energy', 'storage'}
    if not visual and not re.search(r'贴图|纹理|动作|姿态|\btextures?\b', positive, re.I) and (
            other or re.search(r'等级|耐力|体力|移速|掉血|伤害|判定|倍率|数值|翻译|本地化|悬停显示|stamina|孵化时间|孵化概率|孵化条件', text)):
        for domain in direct.keys() & (ASSET_MECHANISMS - set(VFX) | {'vfx_timing'}):
            # “蹲下时背包浮空”中的背包是可见挂件，不能只剩库存规则。
            if domain == 'relation' and CROUCH.fullmatch(briefs[domain][0]):
                continue
            # 已定位到持物画面异常时，“物品”或“方向不一致”不能把它降成纯逻辑问题。
            if domain in ('held_motion', 'loaded_ammo') and any(
                    GRIP_FAULT.fullmatch(t) or AMMO_AXIS.fullmatch(t) for t in briefs.get(domain, ())):
                continue
            direct.pop(domain)
    if direct.get('worldgen') == ['结构'] and direct.keys() & MEDIA_DOMAINS:
        direct.pop('worldgen')
    if direct.keys() & MEDIA_DOMAINS and not re.search(r'注册|控制器|存储|配方|逻辑|联机|网络|同步|交互|掉落|代码|接口|报错|加载|属性|倍率|判定|指令', positive):
        # 排除仅出现在美术分句中的题材名。
        clauses = re.split(r'[，。；,;\n]', positive.casefold())
        for d in ('machine', 'item', 'entity', 'storage', 'block', 'gui'):
            relevant = [p for p in clauses if any(t in p for t in direct.get(d, ()))]
            if relevant and all(re.search(r'建模|模型|贴图|纹理|动画|动作|特效|像素|图标|造型|骨骼|音效', part)
                                and not re.search(r'有电|停工|保留|菜单显示|增加|减少', part) for part in relevant):
                direct.pop(d)
    if direct.get('storage') == ['背包'] and re.search(r'看[看下]|查看|检查|打开', positive) and not re.search(r'开发|实现|修复|同步|存储|转移|丢失|复制|界面|菜单', positive):
        direct.pop('storage')  # 读玩家物品栏，不推荐自动化库存交接。
    if direct.get('tick') == ['卡顿'] and re.search(r'动作|动画|出手|录像|录下来', positive):
        direct.pop('tick')
    if direct.get('command') == ['指令'] and '创造栏' in positive and re.search(r'指令.*(?:拿到|获取|获得)', positive):
        direct.pop('command')
    if re.search(r'(?:矿井|遗迹|地牢|村庄|要塞).{0,8}(?:箱子|宝箱).{0,12}(?:开到|开出|刷出)', positive):
        direct['loot'] = ['箱子'] if '箱子' in positive else ['宝箱']
        if direct.get('storage') == ['箱子']:
            direct.pop('storage')
    if re.search(r'背包.*(?:捡起|捡回|拾取).*(?:没了|消失|清空)', positive):
        if direct.get('storage') == ['背包']:
            direct.pop('storage')
        direct['save'] = [re.search(r'没了|消失|清空', positive)[0]]
    if (behavior := re.search(r'优先追|优先攻击|切换目标|优先锁定|脱战回血|脱战回满', positive)) and re.search(r'boss|首领|怪物|生物|敌人|仇恨', positive, re.I):
        direct.setdefault('ai', [behavior[0]])
    if (structure := re.search(r'(?:生成|刷出).{0,12}(?:哨塔|瞭望塔|遗迹|建筑|村落|营地|城堡|地牢|神庙|村庄)', positive)) and re.search(r'群系|世界|雪山|沙漠|平原|森林|山地|地表|海底|地形|自然生成', positive) and not re.search(r'指令|命令|图标|贴图|示意图', positive):
        direct['placement'] = [structure[0]]
    if 'api' in direct and re.search(r'(?:给|供|向|让)(?:其他|其它|别的|第三方|外部)模组', positive) and re.search(r'查询|调用|访问|对接|提供|开放', positive):
        direct['provider_api'] = direct['api']
        if direct.get('machine') == ['机器'] and not re.search(r'配方|加工|工序|生产', positive):
            direct.pop('machine')
    for domain, cues in action_briefs(positive, excluded).items():
        if domain not in negative:
            direct.setdefault(domain, cues)
    # 动作是待改对象的定语时，以明确限定的交付物为准。
    if re.search(r'(?:仅|只)(?:需|要)?(?:改|调整|修改|换|做)[^，。；,;\n]{0,30}(?:配方|贴图|图标|翻译|声音|音效|数值|倍率|伤害判定)[。！!\s]*$', positive) and not re.search(r'[，。；,;\n]|(?:动画|动作)(?:和|与|及|、|以及)', positive.strip('。')):
        for domain in ('vfx_timing', 'animation'):
            direct.pop(domain, None)
        if not re.search(r'预览臂|映射臂|手臂映射|预览手臂', positive):
            direct.pop('held_motion', None)
    if re.search(r'(?:不要|不加|不用|禁用|禁止|去掉|关闭|不需要|取消|不做)(?:加|做|使用|开启)?(?:泛光|辉光|bloom)', prompt, re.I):
        direct.pop('vfx_light', None)
        negative.add('vfx_light')
    inferred = {}
    for key in direct:
        for target in RELATED.get(key, '').split():
            inferred.setdefault(target, []).append(key)
    for condition, links in CONDITIONS:
        if set(condition.split()) <= direct.keys():
            for target in links.split():
                inferred.setdefault(target, []).append(condition)
    if 'side' in direct and 'diagnose' in intents and re.search(r'类加载|classnotfound|noclassdef|加载失败', text):
        inferred.clear()
    if 'datagen' in direct or 'tag' in direct:
        inferred.pop('item', None)
    for key in direct.keys() | negative:
        inferred.pop(key, None)
    targets = target_stack(positive)
    explicit_mod_scope = bool(re.search(r'模组|minecraft\s*(?:mod|模组)|\bmod\b|mc模组|minecraft mod|loader|api|\.gradle|\.java\b|\.kt\b|服务器', text))
    named_mob = 'mob_family' in direct and MC_MOB.search(positive.casefold())
    evidence = bool(named_mob or scoped_brief or (MC.search(text) and (explicit_mod_scope or len(direct) >= 2 or
                                                         direct.keys() & MEDIA_DOMAINS or direct.keys() & SCOPE_TAGS.values())) or
                    (LOADERS.search(text) and direct and 'microsoft fabric' not in text) or
                    ('block' in direct and '方块' in text and len(direct) > 1 and not FLAT_ART.search(positive)) or
                    ('machine' in direct and direct.keys() & {'storage', 'tick', 'gui', 'energy'}) or
                    ('side' in direct and re.search('单人|单机|专用服务器', text)) or
                    ('save' in direct and re.search('世界|玩家', text)) or
                    ('gui' in direct and 'energy' in direct) or ('entity' in direct and 'animation' in direct) or
                    ('item' in direct and direct.keys() & {'resource', 'model', 'storage'}))
    unrelated = re.search(r'与\s*minecraft\s*无关|无关.*模组|readme|\b(?:react|django|unity|unreal|pandas|tkinter|vue|godot|css|html|pygame|webpack|microsoft fabric)\b', text)
    return direct, inferred, sorted(negative), intents, targets, evidence, unrelated


def sound_cues(text, terms, review):
    """区分制作、听评与程序接入。用同一任务里的声音对象和动作共同判断。"""
    if not terms:
        return []
    if review and any(SOUND_IMPRESSION.fullmatch(t) for t in terms):
        return terms
    for part in sound_parts(text):
        part = re.sub(rf'(?:声音|音效|音频|提示音|声效|{SOUND_SOURCE.pattern})的?(?:图标|贴图|字幕|翻译|文件名|注册名)', '', part)
        subject = next((t for t in terms if (re.search(rf'(?<![a-z0-9_]){re.escape(t)}(?![a-z0-9_])', part)
                                            if t.isascii() else t in part)), None)
        if not subject:
            continue
        if re.search(r'(?:只|仅)(?:修改?|调整|修复|更新)?[^，。；,;\n]*?(?:配置文件|文件路径|注册(?:路径|名|标识)|事件映射|字幕|翻译|图标|贴图)', part):
            continue
        if re.search(r'(?:只|仅)(?:调|改|设置|修改|调整).*(?:播放距离|衰减距离|播放音量|播放次数)', part):
            continue
        listening = SOUND_LISTEN.search(part)
        if not review and listening and re.search(r'(?:只|仅)做.{0,10}(?:试听|盲听|听评)|(?:听听|听一下|试听|盲听|听评).{0,8}做的', part):
            continue
        # “希望像”给出的是目标；“又像”才表示已有版本的误读。
        desired = re.search(rf'(?:希望|想要|设计|做出|做成|制作|保留|有意).{{0,18}}(?:像(?!素)|弹拨感|拨弦感)|'
                            rf'(?:做|配|需要|想要|保留|模仿|模拟|设计|创作).{{0,16}}(?:{RUBBER_TWANG})', part)
        if desired and not listening and not re.search(r'误听|又像|不像|太像|不希望|不想要|不需要|别有|去掉|消除|避免|重做', part):
            if review:
                continue
            return list(dict.fromkeys([subject, desired[0]]))
        if review:
            action = SOUND_REVIEW.search(part) or next((m for t in terms if (m := re.search(re.escape(t)+r'\s*'+SOUND_SIMILARITY, part))), None)
        else:
            part = SYNTHETIC_TONE.sub(' ', part)
            action = re.search(r'拟音|混音|音效库|音响设计|(?:音效|声音|音频)(?:设计|创作|制作|合成|分层|素材)|\bfoley\b', part)
            if not action and not re.search(r'注册|路径|接入|接口|代码|事件|报错|故障', part):
                action = SOUND_SEARCH.search(part) or SOUND_REPLACE.search(part)
            if not action and SOUND_EDIT.search(part):
                action = re.search(r'起音|尾音|余响|音色|质感|节奏|音高|包络|层次|混响|瞬态|低频|高频|主重音|材质|声像(?!素)|立体声宽度', part)
            if not action:
                action = re.search(r'(?:制作|设计|创作|合成|做)(?![^，。；]*?(?:注册|代码|接口|配置|路径|事件))[^，。；]*?(?:触发|播放)(?:时)?的(?:[一二两三四五六七八九十几多\d]+[段套组个种])?(?:音效|声音|提示音|声效)$', part.strip())
        # 排除已有声音事件的注册、播放和字幕维护。
        if not action and not re.search(r'注册|接入|引用|播放|广播|字幕|翻译|路径|接口|调用|代码|事件|触发|\b(?:register|play)\b', part):
            action = listening if review else re.search(r'设计|制作|创作|做(?!验收|审查|审核|听评|检查|测试)|合成|重制|(?<!匹)配(?!置|方|色|比|套|表|额)|\b(?:design|create|make)\b', part)
        if action:
            return list(dict.fromkeys([subject, action[0]]))
    return []


def media_match(hints, text, words, direct):
    """手动和自动检索使用同一适用条件；匹配项只报告题面中的证据。"""
    if hints[0] in ('音效创作', '音效验收'):
        matched = sound_cues(text, direct.get('sound', ()), hints[0] == '音效验收')
        return ('sound', matched, cue_score(matched) + 7) if matched else None
    route = next((MECHANISM_TAGS[t] for t in hints if t in MECHANISM_TAGS), None)
    actual = [t for t in hints if (t in words if t.isascii() else t in text)]
    if route:
        if route not in direct:
            return None
        cues = direct[route]
        # 专项委托可以由关系识别（如“盾面出现涟漪”），但不能倒灌同卡上的其他宽泛词。
        matched = list(dict.fromkeys(cues))
        # 关系推断弱于直接命中；仅由媒介触发的补充检查排在通则之后。
        if not set(actual) & set(cues) and not set(cues) - MEDIUM:
            return route, matched, cue_score(matched)
        return route, matched, cue_score(matched) + (7 if set(actual) & set(cues) else 5)
    if not actual:
        return None
    if set(actual) <= {'旋转', '曲线', '回程', '停止', '重载', '多实例', '时长', '机器人', '木偶', '剪影', 'attack', 'loop', 'hold', 'instance', 'reload'}:
        return None
    # 短语还可能用于程序接入、翻译和数值规则。不能靠「悬停」「机器」之类的子串转到美术。
    if TECHNICAL.search(text) and not direct.keys() & ASSET_MECHANISMS and not set(actual) - MEDIUM:
        return None
    if 'sound' in direct and not direct.keys() & (MEDIA_DOMAINS - {'sound'}) and not set(actual) & set(direct['sound']):
        return None
    domain = next((d for d in direct if d in MEDIA_DOMAINS and set(direct[d]).intersection(actual)), None)
    if not domain:
        if not set(actual) - MEDIUM:
            return None
        # 精确的专业词可单独手查，但没有领域证据时不自动跨到另一类委托。
        domain = 'media'
    return domain, actual, cue_score(actual) + 3


def retrieve(db, direct, inferred, excluded, intents, scope, trace, deadline, text):
    ranked = []
    refused = trace['rejected']
    bias = preferences()
    words = set(re.findall('[a-z0-9_]+', text))

    def eligible(card):
        summary = card['summary']
        reason = next((field for field in ('versions', 'loaders') if card[field] and
                       not set(card[field].split()) <= set(scope[field])), None)
        if not reason and (summary.startswith('查阅「') or '|' in summary or len(summary) < 18):
            reason = '缺少独立判断'
        # 风险分流卡只按正向委托入选。其条件对比会同时提到相邻范围（如客户端与服务端）。
        if not reason and excluded and card.get('hints', '').partition(' ')[0] not in CHECK_TAGS and matches(summary.casefold(), {d: DOMAINS[d] for d in excluded}):
            reason = '用户排除'
        if reason and len(refused) < 40:
            refused.append([card['id'], reason])
        return not reason

    # 只读小型媒体词表，避免大类高频词的 SQL 截断或跨域候选吞掉专项卡。
    if direct.keys() & MEDIA_DOMAINS:
        for row in db.execute('select * from cards where source=?', (MEDIA,)):
            card = dict(row)
            hit = media_match(card.pop('hints').split(), text, words, direct)
            if not hit or not eligible(card):
                continue
            domain, matched, score = hit
            if domain not in direct:
                continue
            card.update(domain=domain, matched=matched, related=[], **recommendation(card['id'], score, bias))
            ranked.append(card)

    for domain in [*direct, *inferred][:14]:
        if perf_counter() > deadline:
            raise TimeoutError
        if domain in ASSET_MECHANISMS or (domain in MEDIA_DOMAINS and any(c['domain'] == domain for c in ranked)):
            continue
        terms = ([DOMAINS[domain].split()[0]] if domain in SCOPE_TAGS.values() else
                 list(dict.fromkeys(direct.get(domain, []) + DOMAINS[domain].split()[:4]))[:8])
        scores = {}
        for term in terms:
            for key, weight in db.execute('select id,weight from terms where term=? and weight>=4 order by weight desc limit 48', (term,)):
                scores.setdefault(key, {})[term] = weight
        keys = sorted(scores, key=lambda k: (-max(scores[k].values()), -len(set(scores[k]) & set(direct.get(domain, ()))), k))[:64]
        if not keys:
            continue
        query = 'select * from cards where id in (' + ','.join('?' * len(keys)) + ')'
        best = []
        for row in db.execute(query, keys):
            card = dict(row)
            if card['source'] == MEDIA or not eligible(card):
                continue
            summary = card['summary']
            key = card['id']
            hits = scores[key]
            declared = card.pop('hints').split()
            scenario = SCOPE_TAGS.get(declared[0]) if declared else None
            if scenario or domain in SCOPE_TAGS.values():
                if scenario == domain:
                    cues = direct[domain]
                    card.update(domain=domain, matched=cues, related=[], **recommendation(key, cue_score(cues) + 9, bias))
                    best.append(card)
                continue
            body = (card['title'].split(' · ')[-1] + ' ' + summary.partition(' 边界：')[0]).casefold()
            exact = set(hits).intersection(direct.get(domain, ()))
            contextual = [t for d, cues in direct.items() if d != domain for t in cues
                          if t in declared or (not declared and not t.isascii() and t in body)]
            if card['source'].endswith('.tsv'):
                # 一个泛词不能把某个模组的制作或玩法案例当成通则。
                evidence = independent_terms(t for t in declared if (t in words if t.isascii() else t in text))
                if not system_evidence(evidence) or not exact.intersection(evidence):
                    continue
            if domain in MEDIA_DOMAINS and not (exact - MEDIUM or TECHNICAL.search(text) or 'diagnose' in intents):
                continue
            if declared:
                exact.intersection_update(declared)
                if not exact and not set(hits).intersection(declared):
                    continue
            else:
                # 普通文档没有手工适用条件。标题片段、文件总标题、跨域同名和联想词不能单独作证。
                focus = card['title'].split(' · ')[-1].casefold()
                body_words = set(re.findall('[a-z0-9_]+', body))
                exact = {t for t in exact if (t in body_words if t.isascii() else t in body)}
                if not exact or not (len(independent_terms(exact)) >= 2 or
                                     any(t in focus and len(t) >= 3 and t != 'api' for t in exact if t not in MEDIUM)):
                    continue
                if 'minecraft-mcp' in card['source'] and not re.search(r'\bmcp\b|实机|假玩家|测试端|客户端验收', text):
                    continue
                if (domain not in MEDIA_DOMAINS and not direct.keys() & MEDIA_DOMAINS and
                        re.search(r'art|model|animat|vfx|pixel', card['source'])):
                    continue
            score = (max(hits.values()) / 2 + card['priority'] / 2 + cue_score(exact)
                     + min(5, len(independent_terms(contextual)) * 2) + 2 * bool(card['versions'] or card['loaders']))
            if domain in inferred or not exact:
                score *= 0.6
            if not exact:
                # 没命中原词时只允许该领域明确的入口；排除偶然落在同义词列表尾部的旁支。
                if domain == 'api' or not set(DOMAINS[domain].split()[:2]).intersection(declared):
                    continue
            card.update(domain=domain, matched=sorted(exact), related=inferred.get(domain, []),
                        expanded=sorted(set(hits) - exact), **recommendation(key, score, bias))
            best.append(card)
        if any(c['matched'] for c in best):
            best = [c for c in best if c['matched']]
        ranked.extend(sorted(best, key=lambda c: -c['score'])[:3])
    chosen = []
    seen = {}
    for card in sorted(ranked, key=lambda c: (-c['score'], c['id'])):
        domain = card['domain']
        if any(c['id'] == card['id'] for c in chosen):
            continue
        # 同一个领域只有独立的需求证据才能再占一个位置，不用近义改写凑数。
        if domain in seen:
            new = set(card['matched'])
            if not seen[domain] or not new - seen[domain] or not seen[domain] - new:
                continue
            if len(independent_terms(new | seen[domain])) < 2:
                continue
            seen[domain] = None
        else:
            seen[domain] = set(card['matched'])
        chosen.append(card)
    trace['candidates'] = [{k:c.get(k, []) for k in ('id','domain','matched','expanded','related','relevance','bias','score')}
                           for c in chosen]
    return chosen


def inject(request, debug=None):
    start = last = perf_counter()
    times = dict.fromkeys(('analysis','environment','index','retrieval','context'), 0)
    trace = {} if debug is None else debug
    trace.update(selected=[], intents=[], tokens=0, rejected=[], candidates=[], timings_ms=times)

    def mark(stage):
        nonlocal last
        now = perf_counter()
        times[stage] = round((now-last)*1000, 3)
        last = now

    try:
        prompt = request.get('prompt')
        if not isinstance(prompt, str) or not prompt.strip():
            return ''
        # 卡片可能同时包含玩法和美术经验，明确退出时整次跳过自动注入。
        if OPT_OUT.search(prompt):
            return ''
        prompt = development_request(prompt[:8192])
        deadline = start + int(os.getenv('MC_HOOK_TIMEOUT_MS', '350')) / 1000
        direct, inferred, excluded, intents, targets, evidence, unrelated = analyze(prompt)
        trace.update(direct=direct, inferred=inferred, exclusions=excluded, intents=intents, targets=targets)
        mark('analysis')
        if unrelated or not direct or int(request.get('budget', 1)) <= 0:
            return ''
        cwd = request.get('cwd')
        if cwd and not Path(cwd).is_dir():
            return ''
        project = env.detect(cwd) if cwd else dict(minecraft=False, versions=[], loaders=[])
        mark('environment')
        trace['environment'] = project
        # 独立模型工作区常无构建文件。已有本地工程只用于判断这次美术请求，不推断版本或加载器。
        asset_workspace = (direct.keys() & BRIEF_DOMAINS.values() and not project['minecraft'] and not evidence and cwd
                           and any(p.is_file() for p in Path(cwd).glob('*.bbmodel')))
        if request.get('host') == 'dsh':
            # 工具名、工程类型和通用开发术语都不能单独证明任务是模组开发。
            subject = EXCLUDE.sub(' ', prompt[:8192]).casefold()
            tooling = re.search(r'dsh|deepseek harness|\bmcp\b|blockbench[ -]?mcp|skill|上下文|提示词|插件管理|工具注册|工具列表|hook', subject)
            gameplay = direct.keys() & {'block', 'recipe', 'loot', 'worldgen', *SCENARIO_TAGS.values(), 'entity', 'machine', 'datagen', 'particle', 'chunk'}
            asset = re.search(r'(?:制作|绘制|画|设计|修改|导出|做|create|model)\s*.{0,20}(?:模型|贴图|纹理|动画|uv|texture|animation)', subject)
            tool_setup = tooling and re.search(r'工具(?:注册|列表)|加载失败|安装插件|插件管理|\b(?:dsh|hook)\b|deepseek harness', subject)
            if ('blockbench' in subject or 'bbmodel' in subject) and not tool_setup and direct.keys() & ASSET_MECHANISMS:
                asset = True
            specific = re.search(r'net\.minecraft|blockentity|itemstack|deferredregister|geckolib|mixin|runclient|runserver|forgegradle|neogradle|fabricmc', subject)
            if tooling and not (gameplay or specific or asset or (direct.keys() & {'client_setup', 'ingame_regression'} and not tool_setup)):
                return ''
            explicit = re.search(r'minecraft|我的世界|模组|(?<![a-z])mc(?![a-z])', subject)
            local_task = project['minecraft'] and (gameplay or asset or direct.keys() & {'client_setup', 'ingame_regression', 'inventory_ui', 'feedback', 'hit_check'} or
                                                    direct.keys() & {'provider_api', 'placement'} or
                                                    re.search(r'boss|首领|怪物|寻路|仇恨|药水|背包|漏斗|战利品|物品栏|(?:新增|添加|加个)指令|实体|装备|盔甲', subject) and direct.keys() & {'ai', 'save', 'effect', 'command', 'tick', 'model'} or
                                                    '创造栏' in direct.get('registry', ()) or direct.keys() & ASSET_MECHANISMS or
                                                    any(sound_cues(subject, direct.get('sound', ()), review) for review in (True, False)) or
                                                   (evidence and direct.keys() & {'storage', 'energy', 'shader', 'item', 'registry', 'save', 'sync'}))
            if not (specific or explicit or targets['loaders'] or local_task or asset_workspace or
                    ('mob_family' in direct and MC_MOB.search(subject)) or
                    (asset and ('blockbench' in subject or 'bbmodel' in subject))):
                return ''
        elif not evidence and not project['minecraft'] and not asset_workspace:
            return ''
        # 不能用当前工程填补提示词中刻意比较的多个值，也不能把迁移源端的加载器拼给目标端。
        raw = EXCLUDE.sub(' ', prompt).casefold()
        mentions = {'versions': re.findall(r'(?<![\d.])' + env.VERSION, raw), 'loaders': LOADERS.findall(raw)}
        scope = {field: values or (project[field] if not mentions[field] and len(project[field]) == 1 else [])
                 for field, values in targets.items()}
        trace['scope'] = scope
        with closing(sqlite3.connect(INDEX.as_uri()+'?mode=ro', uri=True, timeout=0.03)) as db:
            db.row_factory = sqlite3.Row
            db.set_progress_handler(lambda: int(perf_counter() > deadline), 500)
            db.execute('select fingerprint from metadata').fetchone()
            mark('index')
            cards = retrieve(db, direct, inferred, excluded, intents, scope, trace, deadline, raw)
        mark('retrieval')
        limit = 300 if len(direct) == 1 and 'consult' in intents else 1500 if len(direct) >= 5 else 800
        budget = min(1500, int(os.getenv('MC_HOOK_BUDGET', '1500')), int(request.get('budget', limit)))
        trace['budget'] = budget
        header = '[Minecraft Modding Knowledge]'
        for name, info in [('工程', project), ('提示指定', targets)]:
            stack = info['versions'] + info['loaders']
            if stack:
                header += ' ' + name + ' ' + '/'.join(stack)
        header += '\n'
        entries = [(c['id'] + ':' + c['hash'], f"- {c['summary']}（来源：{c['source']}#L{c['line']}）\n") for c in cards]
        if not entries or perf_counter() >= deadline:
            return ''
        ttl = int(request.get('ttl', os.getenv('MC_HOOK_TTL', '86400')))
        indices = env.claim(request, dict(project, targets=scope), entries, budget-env.cost(header), ttl)
        result = (header + ''.join(entries[i][1] for i in indices)).rstrip() if indices else ''
        trace.update(selected=[cards[i] for i in indices], tokens=env.cost(result), context_chars=len(result))
        mark('context')
        return result
    except Exception as error:
        trace['error'] = type(error).__name__
        return ''
    finally:
        mark('last')
        times.pop('last')
        times['total'] = round((last-start)*1000, 3)


if __name__ == '__main__':
    try:
        sys.stdout.buffer.write(inject(json.load(sys.stdin.buffer)).encode())
    except Exception:
        pass
