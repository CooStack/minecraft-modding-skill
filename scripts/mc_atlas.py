"""构建分版本源码导航。仅构建需要 tree-sitter-language-pack==0.13.0。"""
import argparse
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
from zipfile import ZipFile
import zlib

if __package__:
    from .mc1211_build_kb import SKILL_DIR, sha256, source_side, PACKAGE_RE
else:
    from mc1211_build_kb import SKILL_DIR, sha256, source_side, PACKAGE_RE


# 最长包前缀优先；每条依次给出追踪入口、检查路径和故障分界。
ROUTES = '''
world.level.levelgen.feature 特征生成 Feature 从配置解码追到放置返回值 地形已生成却无特征时检查基岩替换条件与高度
world.level.levelgen.placement 放置规则 PlacedFeature 逐层记录修饰器前后的候选坐标 候选归零时检查群系过滤与随机次数
world.level.levelgen.structure 结构生成 Structure 从起点筛选追到拼图部件和包围盒 跨区块缺块时核对裁剪范围
world.level.levelgen 世界生成 NoiseBasedChunkGenerator 用固定种子比对密度采样、填充和表面阶段 地形断层先检查采样坐标和噪声设置
world.level.biome 群系 Biome 从气候采样追到群系持有者再查生成设置 分布偏移先核对四分之一坐标换算
world.level.chunk 区块 ChunkAccess 从区块状态追到分节读写和高度图 方块丢失时分开检查节索引与保存标记
world.level.block.entity 方块实体 BlockEntity 从创建追到加载、更新和保存 重进丢值先核对变脏通知与序列化键
world.level.block.state 方块状态 BlockState 从属性定义追到默认状态和状态迁移 非法属性先比对属性实例与允许值
world.level.block 方块 Block 从放置上下文追到邻居更新与掉落 循环更新检查状态相等性和通知标志
world.level.material 流体材质 FlowingFluid 从流体状态追到扩散方向和计划刻 停流先检查相邻空隙与调度条件
world.level.storage.loot 战利品 LootTable 从上下文参数追到条件、池和函数 空掉落先核对参数集与随机源
world.level.storage 世界存储 LevelStorageSource 从世界目录追到数据读取和回写 存档不可读先区分会话锁与数据版本
world.level.lighting 光照 LevelLightEngine 从光源变化追到区块分节传播 残影先核对天空光与方块光队列
world.level.pathfinder 寻路 PathFinder 从节点代价追到开放集和路径重建 提前结束检查访问预算与可达距离
world.level 世界 Level 从位置读取追到写入通知和刻调度 两端不一致先确认逻辑侧与区块加载状态
world.entity.ai.behavior 行为 Behavior 从记忆前置条件追到启动和停止 行为中断先核对超时与记忆擦除
world.entity.ai.goal 目标 GoalSelector 从优先级追到互斥标志和继续判定 目标饥饿检查高优先级占用
world.entity.ai 实体智能 Brain 从传感器写入追到活动选择和记忆消费 不行动先核对记忆注册与过期时间
world.entity.player 玩家 Player 从输入意图追到能力检查和物品栏修改 状态回滚先核对服务端授权
world.entity.projectile 抛射物 Projectile 从发射者追到轨迹更新与碰撞分派 穿透异常检查命中过滤和所有者
world.entity 实体 Entity 从类型构造追到加入世界、刻更新和移除 幽灵实体先核对跟踪范围与移除原因
world.item.crafting 配方 RecipeManager 从配方加载追到输入匹配与结果装配 不匹配先检查配方类型和输入槽位
world.item 物品 ItemStack 从物品栈组件追到使用结果与数量变更 属性丢失时比较复制前后的组件补丁
world.inventory 容器 AbstractContainerMenu 从槽位点击追到快速移动和同步 回弹先核对槽位编号与状态序号
world.phys 物理 AABB 从边界盒追到射线相交和碰撞裁剪 假命中检查局部与世界坐标
world.effect 状态效果 MobEffectInstance 从叠加判定追到周期执行与移除 持续时间异常检查隐藏效果链
world.damagesource 伤害 DamageSource 从伤害类型追到直接来源和责任实体 归属错误检查间接来源与标签
core.registries 注册表 BuiltInRegistries 从注册键追到引导回调和冻结 缺项先检查命名空间与初始化次序
core.component 数据组件 DataComponentPatch 从组件类型追到默认值与差异应用 同步缺值核对持久化与网络编解码器
core.particles 粒子参数 ParticleType 从类型追到参数编码和客户端解码 参数错位检查读取次序与类型对应
core 核心容器 Registry 从键查找追到持有者绑定与访问视图 未绑定时检查注册表所有者与生命周期
resources 资源标识 ResourceKey 从标识解析追到注册表键与上下文查找 查找失败核对路径大小写和注册表维度
tags 标签 TagLoader 从标签文件追到依赖排序与集合绑定 缺成员区分可选引用和循环依赖
network.protocol 协议 Packet 从包类型追到编码和监听器分派 解码失败检查协议阶段与方向
network.chat 文本 Component 从文本内容追到样式继承与翻译 文本缺失先检查翻译键与参数数量
network 网络 Connection 从连接建立追到通道处理与发送 断线先检查管线顺序与线程切换
server.level 服务端世界 ServerLevel 从世界刻追到区块加载与实体跟踪 不更新时检查区块票据和模拟距离
server.packs 资源包 ReloadableResourceManager 从包选择追到资源堆栈和重载监听器 覆盖失效核对优先级和重载阶段
server.commands 服务端命令 ExecuteCommand 从子命令注册追到上下文重定向 结果错误检查执行者和维度切换
commands 命令 Commands 从参数树追到解析和执行 无补全时区分权限谓词与参数解析失败
server 服务端 MinecraftServer 从启动追到每刻任务和关闭保存 卡顿先区分主线程任务与世界刻
client.renderer.entity 实体渲染 EntityRenderDispatcher 从实体类型追到渲染器选择与姿态变换 错位检查插值与相机原点
client.renderer.texture 纹理 TextureManager 从资源读取追到纹理上传和释放 黑图检查重载后的句柄与图集坐标
client.renderer 渲染 GameRenderer 从帧入口追到世界绘制和后处理 缺画面先核对目标绑定、深度状态与提交时机
client.gui 界面 GuiGraphics 从布局追到裁剪、绘制和输入分派 点击偏移检查窗口缩放与逻辑坐标
client.model 模型 ModelPart 从层定义追到姿态重置与部件绘制 动画串帧检查共享部件的复位时机
client.particle 粒子 ParticleEngine 从提供者选择追到更新队列和渲染 批次缺失检查类型分组与粒子寿命
client.multiplayer 客户端联机 ClientPacketListener 从接包追到客户端世界状态应用 瞬移回滚核对预测确认序号
client.resources 客户端资源 ModelManager 从资源发现追到准备和应用阶段 热重载残留检查缓存失效顺序
client 客户端 Minecraft 从主循环追到输入采样和帧调度 卡帧先区分逻辑刻与绘制耗时
com.mojang.blaze3d 图形后端 RenderSystem 从渲染命令追到资源绑定和提交 后端差异先核对上下文能力与资源生命周期
nbt 二进制标签 CompoundTag 从类型标识追到读写和深度限制 空值检查标签类型与缺键处理
data 数据生成 DataGenerator 从提供者注册追到输出路径与缓存 文件缺失检查启用条件和命名空间
util.datafix 数据迁移 DataFixers 从存档版本追到模式选择和转换链 升级丢字段检查目标类型与版本边界
util 工具 Mth 从调用参数追到转换结果与边界处理 精度异常核对舍入方式与溢出
advancements 进度 Advancement 从条件触发追到要求组合和奖励 未解锁检查条件分组与监听注册
sounds 声音 SoundEvent 从事件标识追到播放参数和距离 无声检查资源键与衰减范围
stats 统计 Stat 从统计类型追到值绑定和计数更新 重复计数检查触发侧与身份键
world 游戏规则 InteractionResult 从交互结果追到消费判定和后续操作 重复执行检查成功分支是否截断
* 基础设施 SharedConstants 从包声明追到外部导入与公开入口 版本不符先核验源码摘要和依赖命名空间
'''


def routes():
    for line in ROUTES.strip().splitlines():
        key, *info = line.split()
        prefix = '' if key == '*' else key if key.startswith('com.') else 'net.minecraft.' + key
        yield prefix, ('base' if not prefix else key.replace('.', '-'), *info)


def route(pkg):
    return max((r for r in routes() if not r[0] or (pkg + '.').startswith(r[0] + '.')), key=lambda r: len(r[0]))[1]


def scan(parser, raw):
    root = parser.parse(raw).root_node
    symbols, refs, imports = [], defaultdict(set), []
    types = {'class_declaration', 'interface_declaration', 'record_declaration', 'enum_declaration', 'annotation_type_declaration'}
    methods = {'method_declaration', 'constructor_declaration', 'compact_constructor_declaration', 'annotation_type_element_declaration'}
    stack = [(root, '')]
    while stack:
        node, owner = stack.pop()
        t = node.type
        if t in ('identifier', 'type_identifier'):
            refs[node.text.decode()].add(node.start_point.row + 1)
            continue
        if t == 'import_declaration':
            imports.append((node.text.decode().split()[-1].rstrip(';'), node.start_point.row + 1))
        kind = None
        if t in types:
            kind = 'class'
        elif t in methods:
            kind = 'method'
        elif t == 'enum_constant' or (t == 'variable_declarator' and node.parent.type in ('field_declaration', 'constant_declaration')) or (t == 'formal_parameter' and node.parent.parent.type == 'record_declaration'):
            kind = 'field'
        if kind:
            name = node.child_by_field_name('name')
            if name:
                word = name.text.decode()
                if kind == 'class':
                    owner = (owner + '.' + word).strip('.')
                params = node.child_by_field_name('parameters') if kind == 'method' else None
                symbols.append((kind, owner, word, name.start_point.row + 1, node.end_point.row + 1, ' '.join(params.text.decode().split()) if params else ''))
        stack.extend((child, owner) for child in reversed(node.named_children))
    return symbols, refs, imports, root.has_error


def build(version, source, out):
    from tree_sitter_language_pack import get_parser
    parser = get_parser('java')
    db = sqlite3.connect(':memory:')
    db.executescript('''
    CREATE TABLE files(id INTEGER PRIMARY KEY,path UNIQUE,pkg,topic,side,lines,syntax_error);
    CREATE TABLE symbols(file,kind,owner,name,line,last,params);
    CREATE TABLE refs(name PRIMARY KEY, locations) WITHOUT ROWID;
    CREATE TABLE meta(version,source,digest);
    ''')
    digest = sha256(source)
    db.execute('INSERT INTO meta VALUES(?,?,?)', (version, source.name, digest))
    postings = defaultdict(bytearray)
    packages, edges = {}, []
    with ZipFile(source) as archive:
        paths = sorted(p for p in archive.namelist() if p.endswith('.java'))
        if not paths:
            raise ValueError(f'{source} 中没有 .java 文件；用 --source 指定原版源码 ZIP')
        for path in paths:
            if path.endswith('net/minecraft/SharedConstants.java'):
                match = re.search(rb'\bVERSION_STRING\s*=\s*"([^"]+)"', archive.read(path))
                if match and match[1].decode() != version:
                    raise ValueError(f'--version 为 {version}，{path} 中的 VERSION_STRING 为 {match[1].decode()}')
        for fid, path in enumerate(paths, 1):
            raw = archive.read(path)
            text = raw.decode('utf-8-sig')
            match = PACKAGE_RE.search(text)
            pkg = match[1] if match else ''
            topic = packages.setdefault(pkg, route(pkg)[0])
            symbols, refs, imports, error = scan(parser, raw)
            db.execute('INSERT INTO files VALUES(?,?,?,?,?,?,?)', (fid, path, pkg, topic, source_side(pkg, path), len(text.splitlines()), error))
            db.executemany('INSERT INTO symbols VALUES(?,?,?,?,?,?,?)', ((fid, *row) for row in symbols))
            for name, lines in refs.items():
                postings[name].extend(f'{fid}:'.encode() + ','.join(map(str, sorted(lines))).encode() + b';')
            edges.extend((topic, path, dep, line) for dep, line in imports)
    db.executemany('INSERT INTO refs VALUES(?,?)', ((k, zlib.compress(v)) for k,v in postings.items()))
    db.executescript('CREATE INDEX names ON symbols(name); CREATE INDEX owners ON symbols(file,kind);')
    out.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(out / 'atlas.sqlite') as disk:
        db.backup(disk)
    docs(db, out, version, digest, packages, edges)
    db.close()


def docs(db, out, version, digest, packages, edges):
    topics = {r[0]: r[1:] for _, r in routes() if r[0] in packages.values()}
    relations = defaultdict(dict)
    for topic, path, dep, line in edges:
        parent = dep.rpartition('.')[0]
        while parent and parent not in packages:
            parent = parent.rpartition('.')[0]
        other = packages.get(parent) if parent else None
        if other and other != topic:
            edge = f'`{path}:{line}` 导入 `{dep}`'
            relations[topic].setdefault(('依赖', other), edge)
            relations[other].setdefault(('被引用', topic), edge)
    stats = dict(db.execute('SELECT kind,count(*) FROM symbols GROUP BY kind'))
    total, errors, lines = db.execute('SELECT count(*),sum(syntax_error),sum(lines) FROM files').fetchone()
    summary = f'{total} 个 Java 文件，{len(packages)} 个包，{len(topics)} 个板块，{lines} 行；声明 {stats}；语法恢复文件 {errors}。'
    print(summary)
    cmd = f'python -X utf8 scripts/mc_atlas.py query --version {version}'
    index = [f'# Minecraft {version} 源码地图', summary, f'SHA-256：`{digest}`',
             '构建依赖 tree-sitter-language-pack==0.13.0。查询仅需标准库。版本由调用者按发行来源核实；存在 VERSION_STRING 时额外检查。',
             'ref 精确匹配 Java 标识符，含声明、同名局部变量和导入，跳过注释和字符串。调用目标需另查接收者类型和重载。匿名类成员归入最近的命名类型。语法恢复文件可能漏报。侧别按包路径推测。',
             '源码不入库；原文按文件和行号从同摘要 ZIP 获取，迁移后用 --source 指定。支持 --kind class/method/field/ref/line、--topic、--owner（包内类型名）、--limit。',
             '## 板块']
    for key, (title, anchor, flow, trouble) in topics.items():
        files = list(db.execute('SELECT id,path,pkg,lines FROM files WHERE topic=? ORDER BY path',(key,)))
        counts = Counter(f[2] for f in files)
        index.append(f'- [{title}]({key}.md) · {len(files)} 文件 / {len(counts)} 包')
        page = [f'# {title} · {version}', '[全局地图](index.md)', '## 工作流', flow+'。', '## 关键符号（归档行号）']
        targets = sorted(files, key=lambda f:(Path(f[1]).stem != anchor, -f[3]))
        first = None
        for fid, path, pkg, size in targets[:7]:
            rows = list(db.execute('SELECT kind,owner,name,line,last FROM symbols WHERE file=? ORDER BY CASE kind WHEN "class" THEN 0 WHEN "method" THEN 1 ELSE 2 END,last-line DESC',(fid,)))
            if not rows:
                continue
            first = first or (path, rows[0][2], rows[0][3])
            page.append(f'### `{path}`')
            for kind, n in [('class',1),('method',4),('field',2)]:
                for _, owner, name, line, last in [r for r in rows if r[0]==kind][:n]:
                    page.append(f'- {kind} `{owner if kind=="class" else owner+"#"+name}` L{line}–{last}')
        page.append('## 跨模块关系（静态导入证据）')
        for (direction, other), evidence in relations[key].items():
            page.append(f'- {direction} [{topics[other][0]}]({other}.md)：{evidence}')
        page.extend(['## 排错', trouble+'。','## 查询'])
        if first:
            path, name, line = first
            page.append(f'```text\n{cmd} --kind class --topic {key} {name}\n{cmd} --kind ref {name}\n{cmd} --kind line "{path}:{line}"\n```')
        page.append('## 包覆盖')
        page.extend(f'- `{pkg}`：{n} 文件' for pkg,n in sorted(counts.items()))
        (out / (key+'.md')).write_text('\n\n'.join(page)+'\n', encoding='utf-8')
    (out / 'index.md').write_text('\n\n'.join(index)+'\n', encoding='utf-8')


def source_path(version, filename, explicit=None):
    if explicit is not None:
        return Path(explicit)
    name = Path(filename).name
    if version == '26.4':
        return Path.home() / '.cache/mc-kb' / version / name
    gradle = Path(os.environ.get('GRADLE_USER_HOME') or Path.home() / '.gradle')
    return gradle / 'caches/neoformruntime/intermediate_results' / name


def query(args, out):
    from contextlib import closing
    with closing(sqlite3.connect((out / 'atlas.sqlite').as_uri()+'?mode=ro', uri=True)) as db:
        yield from query_rows(args, db)


def query_rows(args, db):
    version, source, digest = db.execute('SELECT * FROM meta').fetchone()
    if version != args.version:
        raise ValueError(f'--version 为 {args.version}，atlas.sqlite 的 meta.version 为 {version}')
    if args.kind == 'line':
        path, _, number = args.term.rpartition(':')
        source = source_path(version, source, args.source)
        if not source.is_file():
            raise ValueError(f'找不到 {source}；用 --source 指定与索引 SHA-256 一致的源码 ZIP')
        if digest != sha256(source):
            raise ValueError(f'{source} 与索引不匹配；--source 需要 SHA-256 为 {digest} 的源码 ZIP')
        with ZipFile(source) as archive:
            lines = archive.read(path).decode('utf-8-sig').splitlines()
            start = int(number)-1
            if not 0 <= start < len(lines):
                raise ValueError(f'{path} 共 {len(lines)} 行，指定的起始行 {number} 越界；行号从 1 开始')
            for i in range(start, min(len(lines),start+args.limit)):
                yield dict(path=path,line=i+1,text=lines[i])
    elif args.kind == 'ref':
        row = db.execute('SELECT locations FROM refs WHERE name=?',(args.term,)).fetchone()
        if row:
            for chunk in zlib.decompress(row[0]).decode().rstrip(';').split(';'):
                fid, numbers = chunk.split(':')
                path, topic = db.execute('SELECT path,topic FROM files WHERE id=?',(int(fid),)).fetchone()
                if not args.topic or args.topic == topic:
                    for n in numbers.split(','):
                        yield dict(path=path,topic=topic,line=int(n),name=args.term)
    else:
        db.row_factory = sqlite3.Row
        for row in db.execute('''SELECT path,pkg,topic,side,syntax_error,kind,owner,name,line,last,params
            FROM symbols JOIN files ON file=id WHERE name=? AND kind=? AND (? IS NULL OR topic=?)
            AND (? IS NULL OR owner=?) ORDER BY path,line LIMIT ?''',
            (args.term,args.kind,args.topic,args.topic,args.owner,args.owner,args.limit)):
            yield dict(row)
    db.close()


def main():
    from itertools import islice
    if __package__:
        from . import mc_output
    else:
        import mc_output
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--json', action='store_true', help='每行一个 JSON 对象，结果截断提示写入标准错误')
    p.add_argument('action',choices=['build','query'],help='build 重建索引与文档，query 查询现有索引')
    p.add_argument('--version',required=True,choices=['1.21.1','26.4'],help='目标游戏版本')
    p.add_argument('--source',type=Path,help='原版源码 ZIP；build 必填，line 可用它指定移位后的同一归档')
    p.add_argument('--kind',choices=['class','method','field','ref','line'],default='class',
                   help='查声明（默认 class）、标识符出现位置（ref）或源码原文（line）')
    p.add_argument('--topic',help='按板块 ID 筛选声明或引用，如 world-item')
    p.add_argument('--owner',help='按包内类型名筛选声明，嵌套类型用点分隔')
    p.add_argument('--limit',type=int,default=10,help='最多返回的记录数或源码行数，至少 1，默认 10')
    p.add_argument('term',nargs='?',help='query 的精确标识符；line 用 ZIP 内路径:起始行号（从 1 开始）')
    a = p.parse_intermixed_args()
    out = SKILL_DIR / 'references' / ('minecraft-'+a.version) / 'atlas'
    if a.action == 'build':
        if not a.source:
            p.error('build 需要 --source 指定原版源码 ZIP')
        build(a.version,a.source,out)
    else:
        if not a.term or a.limit <= 0:
            p.error('query 需要检索词 term；查原文时填 ZIP 内路径:起始行号' if not a.term else
                    f'--limit 至少为 1，当前为 {a.limit}')
        if a.owner and a.kind in ('ref','line'):
            p.error('--owner 仅适用于 --kind class、method 或 field')
        limit = a.limit
        if a.kind != 'line':
            a.limit += 1
        rows = list(islice(query(a,out),a.limit))
        if a.json:
            for row in rows[:limit]:
                print(json.dumps(row,ensure_ascii=False,separators=(',', ':')))
        elif rows:
            mc_output.atlas(rows[:limit])
        else:
            print('索引未命中；核对标识符大小写、--kind 和筛选条件')
        if len(rows) > limit:
            print('还有结果：增大 --limit 或用 --topic 缩小范围', file=sys.stderr if a.json else sys.stdout)


if __name__ == '__main__':
    main()
