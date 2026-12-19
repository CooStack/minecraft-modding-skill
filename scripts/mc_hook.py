"""提示词路由和本地经验检索。协议适配器只传入本轮文本与会话信息。"""
from contextlib import closing
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from time import perf_counter

import mc_environment as env


INDEX = Path(__file__).resolve().parents[1] / 'assets/mc_hook.sqlite'
# 每行前几个词也用作该概念的检索词。别名与关联只影响召回，正文来自索引。
DOMAINS = {
    'machine': '机器 加工 设备 machine machines 磨粉机 灌溉器 自动化 烤炉 熔炉 furnace',
    'storage': '库存 余量 漏斗 容器 背包 存储 储存 存放 箱子 仓储 物品运输 输送管 管道网络 物流网络 inventory mailbox storage hopper chest itemhandler 槽位 slot',
    'gui': '菜单 界面 面板 gui screen screens menu abstractcontainermenu containerscreen 进度条 窗口',
    'sync': '同步 快照 发包 网络 数据包传输 tracking payload custompacketpayload packet packets sync broadcast 迟加入 重连 联机 不刷新 不更新 不会更新 不一致',
    'side': '服务端 类加载 客户端 专服 服务器 server dedicated multiplayer client dist 单机 单人 联机 多人 noclassdeffounderror classnotfoundexception',
    'save': '存档 持久化 读档 保存 存盘 序列化 nbt compoundtag saveadditional loadadditional setchanged persistence persist 丢失 清零 重启 重进 重新进入 再进 退出游戏 reopen resets disappears',
    'tick': '轮询 调度 性能 缓存 tick ticks ticker getticker 卡顿 每刻 每帧 扫描 开销 tps mspt lag optimize performance',
    'block': '方块 方块实体 blockentity block entity tileentity block blocks blockstate blockitem blockentities blockentitytype blockstates 阶梯 楼梯',
    'item': '物品 物品组件 道具 item items itemstack 组件 镐 工具 装备 datacomponenttype 掉落物',
    'entity': '实体 生物 怪物 entity entities entitytype mob mobs livingentity 动物 怪物生成',
    'recipe': '配方 合成表 合成 recipe recipes recipeserializer recipetype recipeinput',
    'datagen': '数据生成 生成器 数据包 datagen datagenerator datapack gathereddataevent gatherdataevent provider',
    'resource': '贴图 资源包 纹理 资源生成 资源 本地化 语言文件 翻译 简体中文 黑紫 缺图 texture textures png lang localization assets',
    'model': '模型 建模 骨骼 展开 uv blockbench bbmodel geomodel model models 几何 透视 枢轴',
    'creature_art': '生物制作 生物建模 生物模型 生物动画',
    'animation': '动画 控制器 关键帧 geckolib animation animations animationcontroller keyframe 插值 动作衔接 待机 播放 最后一帧',
    'proportions': '灰模 体型 承力结构 负空间 成年体 成年 幼体 幼年 年龄比例 发育比例 幻想生物 躯干比例 juvenile',
    'locomotion': '重心转移 重量感 支撑足 步态 地面接触 脚滑 滑步 关节活动范围 生物力学 奔跑 行走 步行 跑步 爬行 倒退 移动平台 gait footfall',
    'limbs': '四肢 肢体姿态 生物姿态 肩胯 攀爬 屈伸 落脚',
    'object_motion': '物体运动 自由落体 抛物线 脱手 抛掷 碰撞反弹 滑动摩擦 摆锤',
    'transmission': '机械结构 机械传动 连杆 传动比 齿轮 曲柄 啮合 机械臂',
    'motion': '运动轨迹 惯性 支撑转换 速度变化 加速 减速 急停 换向 转向 离地 着陆 起飞 落地',
    'response': '恢复力 弹性 振荡 阻尼 弹簧 回弹 回摆 抖动 震颤 振动 次级运动',
    'wing': '扑翼 上扑 收翼 翼腕 振翅 翼展 翼尖 扇翅 翅膀 下扑 flapping',
    'propulsion': '介质推进 尾鳍 尾推进 划水 游泳 水下推进 飞行动作 滑翔 滑翔机 悬停 倒飞 固定翼 propulsion glider hovering',
    'breakage': '开裂 破裂 断口 保持帧 壳片 破壳 孵化 孵育 破板 破损 碎片 松脱 hold_on_last_frame hatch fracture',
    'micro_motion': '微动作 眨眼 闭眼 表情 睁眼 blink',
    'repeated_form': '重复结构 重复轮廓 脊刺 背鳍 甲片 羽列 鳞片 晶簇 散热片',
    'thin_form': '薄片 厚薄比例 厚宽比 截面比例 厚度比例 侧壁太厚 叶片 花瓣 翼膜 膜面 帆布 收尖 透明裁边 像素裁边 方齿 花冠 盛开的花 盘状花 花丛 花朵 花卉',
    'attachment': '附着位置 连接突兀 根部过渡 像纸片 像贴上去 硬插 接点 叶柄 叶基 无柄叶 翼根 鳍根 嵌板 直插榫',
    'form_context': '形态成因 自然感 生长感 拼装感 造型僵硬 受力不对 返工 改丑了 越做越丑 造型退步 不如原版',
    'clipping': '可见穿模 穿模 互穿 斜穿 穿帮 穿出 露尖 模型审查 模型验收 模型审计',
    'detail_focus': '可选细节 装饰抢焦 细节取舍 多余装饰 花蕊 花丝 抢焦',
    'stroke': '工作行程 空行程 机械动画 工件 加工进度 喷嘴 逐层沉积 3d打印 刀路',
    'material': '材质辨识 覆漆金属 像素簇 像素贴图 材质区分 色阶 木纹 材质试画 材质方向 根尖 炽热 尖端 热源 熔融 暗洞 换色 改色 recolor recolour',
    'surface': '显露面 遮挡面 隐藏面 接合面 露出 显露 漏画 内侧 内壁 内腔 端面 背面 底面 断纹 色带 看不见 看不到 遮住 遮挡 反面 底部 脚底 足底 掌心 腹部 腹侧 仰视',
    'pattern': '交叉图案 跨面衔接 图案交点 交叉纹 跨缝 镜像接缝 条纹断裂',
    'asset_review': '七项独立验收 模型验收 模型交付 视觉验收 观察距离 视觉目标 视觉焦点 过度简化',
    'one_sentence_art': '首稿构图',
    'render': '渲染 渲染层 绘制 render rendering renderer blockentityrenderer entityrenderer posestack 半透明 深度测试',
    'shader': '着色器 光影 shader shaders iris glsl fsh vsh 后处理 framebuffer opengl',
    'particle': '粒子 特效 particle particles 尾迹 particleprovider',
    'sound': '音效 声音 音频 sound sounds soundevent ogg 循环声',
    'registry': '注册 注册表 注册事件 注册名 registry register deferredregister deferredholder registries',
    'build': '构建 打包 依赖 编译 gradle build jar loom forgegradle neogradle runclient runserver classpath toolchain',
    'migration': '迁移 移植 映射 版本升级 升级 降级 迁到 迁至 mappings mojmap yarn parchment port migrate migration upgrade downgrade',
    'mixin': '注入 拦截 mixin mixins inject redirect shadow accessor overwrite invalidinjectionexception 注入点',
    'worldgen': '世界生成 结构 群系 矿脉 地形 生物群系 biome worldgen feature structure jigsaw 维度 矿石',
    'chunk': '区块 卸载 加载权 chunk chunks 走远',
    'test': '验证 测试 回归 gametest test testing smoke 验收',
    'architecture': '架构 复用 职责 重构 多加载器 公共逻辑 模块划分 architecture refactor architectury',
    'kotlin': 'kotlin 扩展函数 顶层 kt 协程',
    'api': '回调 联动 扩展 接口 兼容 api 集成 附属 addon integration overload 签名 重载 替换',
    'interaction': '交互 右键 右击 操作 interaction interact useon useitemon 放置 朝向 点击',
    'crash': '崩溃 闪退 退出 异常 访问被拒绝 error crash exception errorhandling errored nocrash',
    'loot': '掉落 战利品 掉落表 loot loottable lootmodifier',
    'tag': '标签 物品标签 tag tags tagkey',
    'ai': '寻路 目标 行为 ai goal pathfinding brain navigation selector 仇恨 躲避',
    'effect': '效果 状态效果 药水 mobeffect effect potion 增益',
    'command': '命令 指令 command commands brigadier dispatcher',
    'config': '配置 配置文件 config configuration toml',
    'energy': '能量 电容 供电 电量 能源 没电 断电 fe energy',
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
RELATED = {'machine': 'block save', 'storage': 'save', 'gui': 'sync side', 'sync': 'side',
           'tick': 'chunk', 'animation': 'model', 'shader': 'render', 'particle': 'render',
           'mixin': 'api', 'energy': 'machine', 'ai': 'entity', 'migration': 'api'}
CONDITIONS = [('machine storage', 'gui interaction sync side'), ('machine tick', 'sync'),
              ('machine energy', 'save'), ('side gui', 'sync'), ('side sync', 'interaction'),
              ('chunk storage', 'save'), ('item model', 'resource'), ('entity interaction', 'ai')]
BRIEF_DOMAINS = {DOMAINS[key].split()[0]: key for key in ('creature_art', 'surface', 'one_sentence_art', 'attachment', 'form_context')}
FLAT_ART = re.compile(r'图标|像素[画图]|\b(?:icons?|sprites?|pixel art)\b', re.I)
LOCAL_EDIT = re.compile(r'(?:只|仅)(?:改|换|调整|修改)|换色|改色|重着色|\brecolou?r\b', re.I)
ASSET_MECHANISMS = {*BRIEF_DOMAINS.values(), 'proportions', 'locomotion', 'limbs', 'object_motion', 'transmission',
                    'motion', 'response', 'wing', 'propulsion', 'breakage', 'micro_motion', 'repeated_form', 'material',
                    'thin_form', 'detail_focus', 'clipping'}
EXCLUDE = re.compile(r'(?:不(?:要|用|需要|涉及|修改|改动?|做|使用|碰|动|考虑|包含)|无需|排除|忽略|without\b|do not (?:change|touch)|no\b)(?:(?!只做|只要|仅做|仅需)[^，。；,;\n]){0,40}', re.I)
MC = re.compile(r'minecraft|我的世界|模组|方块实体|联机|专服|区块|物品栏|合成表|掉落表|(?<![a-z0-9_])(?:mc|geckolib|blockbench(?:[ -]?mcp)?|bbmodel)(?![a-z0-9_])|\b(?:neoforge|forgegradle|fabricmc|blockentity\w*|tileentity|itemstack|deferredregister|mobeffect|gametest|recipeserializer|custompacketpayload)\b', re.I)
LOADERS = re.compile(r'(?<![a-z])(neoforge|forge|fabric|quilt)(?![a-z])')


def normalize(text):
    words = re.sub(r'([a-z])([A-Z])', r'\1 \2', text).replace('_', ' ')
    words = re.sub(r'\b(block|tile)\s+entit(y|ies)\b', r'\1entit\2', words, flags=re.I)
    return words.casefold().replace('方块实体', 'blockentity').replace('数据生成', 'datagen')


def matches(text, dictionary):
    words = set(re.findall('[a-z][a-z0-9_]*', text))
    return {key: hits for key, aliases in dictionary.items()
            if (hits := [a for a in aliases.split() if (a in words if a.isascii() else a in text)])}


def asset_briefs(positive):
    """只返回有委托上下文支持的线索，自动提示和手动检索共用。"""
    result = {}
    flat = FLAT_ART.search(positive)
    art = flat or re.search(r'造型|贴图|纹理|建模|模型|动画|\b(?:model|texture|animation)s?\b', positive, re.I)
    draw = re.search(r'绘制|(?<!动)画一|(?<!动)画个|重画|\bdraw\b', positive, re.I)
    create = draw or re.search(r'制作|创作|设计|做一|做个|\b(?:design|create)\b', positive, re.I)
    if art and (create or re.search(r'气质|气势|风格', positive)):
        result['asset_review'] = ['视觉目标']
    local = LOCAL_EDIT.search(positive)
    troubleshooting = re.search(r'报错|缺图|不显示|看不见|加载失败|只写|仅写', positive)
    technical = re.search(r'注册|路径|配置|加载器|接口|渲染器|代码|\b(?:register|path|loader|renderer)\b', positive, re.I)
    if not (flat or technical or troubleshooting or re.search('数据建模|数学建模', positive)):
        # 创作时主动检查；局部改形也要复查，但不把只换色当作改形。
        joint = matches(positive, {'attachment': DOMAINS['attachment']})
        shaping = re.search(r'建模|造型|\bmodeling\b', positive, re.I) or (
            create and re.search(r'模型|\bmodels?\b', positive, re.I))
        if not local or re.search(r'位置|角度|朝向|接法|形状|造型|几何', positive):
            if joint:
                result.update(joint)
            elif shaping:
                result['attachment'] = [shaping[0]]
            # 整体静态姿态也要成立；只换色、接入资源和数值问题不推断造型需求。
            if shaping or joint or matches(positive, {'thin_form': DOMAINS['thin_form']}) or re.search(r'模型|blockbench|bbmodel|\bmodels?\b', positive, re.I):
                context = matches(positive, {'form_context': DOMAINS['form_context']})
                if context:
                    result.update(context)
                elif shaping:
                    result['form_context'] = [shaping[0]]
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
    if subject and (production or re.search(r'制作|设计|创建|做一|动画|动作|成[年体].*幼|幼.*成[年体]|blockbench|bbmodel|animations?', positive, re.I)):
        result['creature_art'] = [subject[0]]
    return result


def analyze(prompt):
    prompt = prompt[:8192]
    excluded = ' '.join(EXCLUDE.findall(prompt))
    positive = EXCLUDE.sub(' ', prompt)
    text = normalize(positive) + ' ' + positive.casefold().replace('方块实体', 'blockentity')
    direct = matches(text, DOMAINS)
    for domain in BRIEF_DOMAINS.values():
        direct.pop(domain, None)
    briefs = asset_briefs(positive)
    direct.update(briefs)
    if FLAT_ART.search(positive) and ('one_sentence_art' in briefs or 'material' in direct):
        # 图标的题材名不代表还要做物品逻辑或库存。保留其他分句中的独立需求。
        other_clauses = ' '.join(s for s in re.split(r'[，。；,;\n]', positive) if not FLAT_ART.search(s))
        for domain, nouns in (('item', {'物品', '道具', 'item'}), ('storage', {'背包', '箱子'})):
            if domain in direct and set(direct[domain]) <= nouns and not any(t in other_clauses for t in direct[domain]):
                direct.pop(domain)
    negative = matches(normalize(excluded) + ' ' + excluded.casefold(), DOMAINS).keys() - direct.keys()
    intents = list(matches(text, INTENTS))
    if re.search('(?:exception|error)\\b', text) and 'diagnose' not in intents:
        intents.append('diagnose')
    if 'side' in direct and 'diagnose' in intents:
        direct.setdefault('side', []).append('类加载')
    if 'side' in direct and 'gui' in direct and 'diagnose' in intents and 'server' in intents:
        direct.pop('gui')
    if 'machine' in direct and 'storage' in direct:
        direct.pop('item', None)
    if 'datagen' in direct and 'build' in direct and direct['build'] == ['gradle']:
        direct.pop('build')
    # 区分可视动作与以动作命名的音效、数值或触发条件。
    if direct.get('effect') == ['效果'] and direct.keys() & ASSET_MECHANISMS:
        direct.pop('effect')
    visual = direct.keys() & {'model', 'animation', 'render', 'resource', 'creature_art', 'one_sentence_art'}
    other = direct.keys() & {'item', 'gui', 'loot', 'recipe', 'effect', 'sync', 'ai', 'sound'}
    if not visual and (other or re.search(r'等级|耐力|体力|移速|掉血|stamina|孵化时间|孵化概率|孵化条件', text)):
        for domain in direct.keys() & ASSET_MECHANISMS:
            direct.pop(domain)
    inferred = {}
    for key in direct:
        for target in RELATED.get(key, '').split():
            inferred.setdefault(target, []).append(key)
    for condition, links in CONDITIONS:
        if set(condition.split()) <= direct.keys():
            for target in links.split():
                inferred.setdefault(target, []).append(condition)
    if 'side' in direct and 'diagnose' in intents:
        inferred = {'registry': ['side diagnose']}
    for key in direct.keys() | negative:
        inferred.pop(key, None)
    versions = re.findall(r'(?<![\d.])' + env.VERSION, positive)
    loaders = LOADERS.findall(positive.casefold())
    targets = dict(versions=versions[-1:], loaders=loaders[-1:])
    explicit_mod_scope = bool(re.search(r'模组|minecraft\s*(?:mod|模组)|\bmod\b|mc模组|minecraft mod|loader|api|\.gradle|\.java\b|\.kt\b|服务器', text))
    evidence = bool((MC.search(text) and (explicit_mod_scope or len(direct) >= 2 or briefs or direct.keys() & ASSET_MECHANISMS)) or
                    (loaders and direct and 'microsoft fabric' not in text) or
                    ('block' in direct and '方块' in text and len(direct) > 1) or
                    ('machine' in direct and direct.keys() & {'storage', 'tick', 'gui', 'energy'}) or
                    ('side' in direct and re.search('单人|单机|专用服务器', text)) or
                    ('save' in direct and re.search('世界|玩家', text)) or
                    ('gui' in direct and 'energy' in direct) or ('entity' in direct and 'animation' in direct) or
                    ('item' in direct and direct.keys() & {'resource', 'model', 'storage'}))
    unrelated = re.search(r'与\s*minecraft\s*无关|无关.*模组|readme|\b(?:react|django|unity|unreal|pandas|tkinter|vue|godot|css|html|pygame|webpack|microsoft fabric)\b', text)
    return direct, inferred, sorted(negative), intents, targets, evidence, unrelated


def retrieve(db, direct, inferred, excluded, intents, scope, trace, deadline):
    ranked = []
    refused = trace['rejected']
    for domain in [*direct, *inferred][:14]:
        if perf_counter() > deadline:
            raise TimeoutError
        if domain in BRIEF_DOMAINS.values():
            terms = DOMAINS[domain].split()[:1]
        else:
            terms = list(dict.fromkeys(direct.get(domain, []) + DOMAINS[domain].split()[:4]))[:8]
        scores = {}
        for term in terms:
            for key, weight in db.execute('select id,weight from terms where term=? and weight>=4 order by weight desc limit 48', (term,)):
                scores.setdefault(key, {})[term] = weight
        keys = sorted(scores, key=lambda k: -sum(scores[k].values()))[:50]
        if not keys:
            continue
        query = 'select * from cards where id in (' + ','.join('?' * len(keys)) + ')'
        best = []
        for row in db.execute(query, keys):
            card = dict(row)
            summary = card['summary']
            key = card['id']
            reason = next((field for field in ('versions', 'loaders') if card[field] and
                           not set(card[field].split()) <= set(scope[field])), None)
            if not reason and (summary.startswith('查阅「') or '|' in summary or len(summary) < 18):
                reason = '缺少独立判断'
            if not reason and excluded and matches(summary.casefold(), {d: DOMAINS[d] for d in excluded}):
                reason = '用户排除'
            if reason:
                if len(refused) < 40:
                    refused.append([key, reason])
                continue
            hits = scores[key]
            body = (card['title'] + ' ' + summary).casefold()
            contextual = [d for d, terms in direct.items() if d != domain and any(t in body for t in terms)]
            exact = set(hits).intersection(direct.get(domain, []))
            general = card['source'].startswith('references/experience/') and card['source'].endswith('.md')
            score = (max(hits.values()) + min(9, 3 * (len(hits)-1)) + card['priority'] +
                     6 * bool(exact) + 6 * min(3, len(contextual)) + 9 * general +
                     5 * bool(card['versions'] or card['loaders']) - len(summary) / 80)
            if domain == 'side' and 'diagnose' in intents and '类加载' in hits:
                score += 15
            if domain == 'block' and 'add' in intents and 'creative' in body:
                score += 20
            if score >= 15:
                best.append(dict(card, domain=domain, matched=sorted(hits), related=inferred.get(domain, []),
                                 score=round(score * (0.62 if domain in inferred else 1), 2)))
        ranked.extend(sorted(best, key=lambda c: -c['score'])[:3])
    chosen = []
    seen = set()
    for card in sorted(ranked, key=lambda c: -c['score']):
        if card['domain'] in seen or any(c['id'] == card['id'] for c in chosen):
            continue
        seen.add(card['domain'])
        chosen.append(card)
    trace['candidates'] = [{k:c[k] for k in ('id','domain','matched','related','score')} for c in chosen]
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
        if re.search(r'(?:不许|不允许|不要|禁止|不得|不准|别|不)\s*(?:再)?(?:参考|使用|调用|用|遵循)\s*(?:该|本|此|这个|这份)?\s*\$?(?:skill|技能|向导|我的世界模组开发向导|minecraft-modding-guide)', prompt, re.I):
            return ''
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
            gameplay = direct.keys() & {'block', 'recipe', 'loot', 'worldgen', 'entity', 'machine', 'datagen', 'particle', 'chunk'}
            asset = re.search(r'(?:制作|绘制|画|设计|修改|导出|做|create|model)\s*.{0,20}(?:模型|贴图|纹理|动画|uv|texture|animation)', subject)
            tool_setup = tooling and re.search(r'工具(?:注册|列表)|加载失败|安装插件|插件管理|\b(?:dsh|hook)\b|deepseek harness', subject)
            if ('blockbench' in subject or 'bbmodel' in subject) and not tool_setup and direct.keys() & ASSET_MECHANISMS:
                asset = True
            specific = re.search(r'net\.minecraft|blockentity|itemstack|deferredregister|geckolib|mixin|runclient|runserver|forgegradle|neogradle|fabricmc', subject)
            if tooling and not (gameplay or specific or asset):
                return ''
            explicit = re.search(r'minecraft|我的世界|模组|(?<![a-z])mc(?![a-z])', subject)
            local_task = project['minecraft'] and (gameplay or asset or direct.keys() & ASSET_MECHANISMS or
                                                   (evidence and direct.keys() & {'storage', 'energy', 'shader', 'item', 'registry', 'save', 'sync'}))
            if not (specific or explicit or targets['loaders'] or local_task or asset_workspace or
                    (asset and ('blockbench' in subject or 'bbmodel' in subject))):
                return ''
        elif not evidence and not project['minecraft'] and not asset_workspace:
            return ''
        scope = {field: values or (project[field] if len(project[field]) == 1 else []) for field, values in targets.items()}
        with closing(sqlite3.connect(INDEX.as_uri()+'?mode=ro', uri=True, timeout=0.03)) as db:
            db.row_factory = sqlite3.Row
            db.set_progress_handler(lambda: int(perf_counter() > deadline), 500)
            db.execute('select fingerprint from metadata').fetchone()
            mark('index')
            cards = retrieve(db, direct, inferred, excluded, intents, scope, trace, deadline)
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
