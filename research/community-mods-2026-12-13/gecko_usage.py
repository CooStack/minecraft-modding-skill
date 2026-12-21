"""从本地已锁定的源码归档生成 GeckoLib 消费侧定位表。"""
from collections import defaultdict
import re
import sys
from urllib.parse import quote
import zipfile

from fetch import cache, here

sys.path.insert(0, str(here.parents[1]/'scripts'))
from mc_community import catalog, heads, verified_archive


def scan(row):
    counts = defaultdict(int)
    evidence = defaultdict(list)
    repo = row['repo'] + ('/-' if 'gitlab.com/' in row['repo'] else '')
    base = f"{repo}/blob/{row['sha']}/"
    strip = re.compile(r'//[^\n]*|/\*.*?\*/|""".*?"""|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'',re.S)
    symbol = re.compile(r'\b(?:Geo\w+|Defaulted\w*GeoModel|BakedGeoModel|DataTickets|BoneSnapshot|AutoGlowingTexture|Animatable\w+|RawAnimation|AnimationController|AnimationState|PlayState|BlockAndItemGeoLayer|registerControllers|createInstanceCache|triggerAnim|triggerableAnim|setCustomAnimations|getBone|setAnimation|setAndContinue|thenPlay\w*|thenLoop|addRenderLayer|getModelResource|getTextureResource|getAnimationResource|createGeoRenderer|registerSyncedAnimatable|set\w+KeyframeHandler|setRot[XYZ])\b')
    with zipfile.ZipFile(verified_archive(cache,row)) as archive:
        for entry in archive.infolist():
            path = entry.filename.partition('/')[2]
            if entry.is_dir() or not path.startswith(row['scope']):
                continue
            p = path.lower()
            code = p.endswith(('.java','.kt','.scala','.groovy'))
            if p.endswith(('.geo.json','.animation.json','.animation.json5')):
                counts['格式'] += 1
                if counts['格式']==1:
                    evidence['格式'].append(f'[{path}]({base}{quote(path)})')
            if not code and not p.endswith(('.gradle','.kts','.toml','.properties','fabric.mod.json','quilt.mod.json','pom.xml')):
                continue
            counts['源码' if code else '配置'] += 1
            raw = archive.read(entry)
            if b'geckolib' not in raw.lower():
                continue
            text = raw.decode('utf-8-sig',errors='replace')
            url = base+quote(path)
            if not code:
                for n,line in enumerate(text.splitlines(),1):
                    if 'geckolib' not in line.lower() or line.lstrip().startswith(('#','//','*','/*')):
                        continue
                    kind = '构建' if p.endswith(('.gradle','.kts','pom.xml')) else '元数据'
                    evidence[kind].append(f'[{path}:{n}]({url}#L{n}) `{line.strip()[:180]}`')
                continue
            for token in strip.finditer(text):
                if re.fullmatch(r'"(?:software\.bernie\.geckolib3?|com\.geckolib)(?:\.[\w$]+)+"', token[0]):
                    line_no = text.count('\n', 0, token.start()) + 1
                    evidence['类名'].append(f'[{path}:{line_no}]({url}#L{line_no}) `{token[0]}`')
            clean = strip.sub(lambda m:'\n'*m[0].count('\n')+' ',text)
            imports = []
            names = set()
            points = defaultdict(list)
            for n,line in enumerate(clean.splitlines(),1):
                match = re.search(r'^\s*import\s+(?:static\s+)?(?:software\.bernie\.geckolib3?|com\.geckolib)\.([\w.*]+)',line)
                if match:
                    imports.append(n)
                    names.add(match[1].split('.')[-1])
                else:
                    for word in sorted(set(symbol.findall(line)) | names.intersection(re.findall(r'\w+',line))):
                        points[word].append(n)
            if imports:
                kind = '示例' if re.search(r'/(?:examples?\w*|tests?\w*|demo)/','/'+p) else '导入'
                start = imports[0]
                detail = '；'.join(f'`{word}` '+','.join(map(str,lines)) for word,lines in points.items())
                detail = '导入行 '+','.join(map(str,imports))+'。'+(detail or '未匹配关键符号，需回看导入用途')
            else:
                mention = re.search(r'(?i)geckolib',clean)
                if not mention:
                    continue
                start = clean.count('\n',0,mention.start())+1
                kind = '其他'
                detail = '可选依赖探测或变形动画桥接，未直接导入库类型' if row['id']=='neo-origins' else '无直接导入；核对包名、全限定名或兼容桥接'
            evidence[kind].append(f'[{path}:{start}]({url}#L{start}) {detail}')
    return counts,evidence


def main():
    historical = [r for r in catalog() if r['id']==r['project'] and 'warning' not in r]
    current = [r for r in heads(cache) if r['id']!='geckolib'] if (cache/'heads.json').exists() else []
    if current and {r['id'] for r in current}!={r['id'] for r in historical}:
        raise ValueError('主模组覆盖不完整')
    groups = defaultdict(list)
    for r in current+historical:
        groups[r['id'],r['sha']].append(r)
    summary = ['|项目 / 提交|清单|源码 / 配置文件|导入 / 示例文件|构建 / 元数据行|格式文件|其他源码|类名字符串|',
               '|---|---|---:|---:|---:|---:|---:|---:|']
    sections = []
    for (project,sha),rows in sorted(groups.items()):
        row = rows[0]
        counts,hits = scan(row)
        versions = '、'.join(r['mc'] for r in rows)
        repo = row['repo'] + ('/-' if 'gitlab.com/' in row['repo'] else '')
        label = f'[{project} · {sha[:12]}]({repo}/tree/{sha}/{quote(row["scope"])})'
        summary.append(f"|{label}|{versions}|{counts['源码']} / {counts['配置']}|{len(hits['导入'])} / {len(hits['示例'])}|{len(hits['构建'])} / {len(hits['元数据'])}|{counts['格式']}|{len(hits['其他'])}|{len(hits['类名'])}|")
        if not any(hits.values()):
            continue
        sections.extend(['',f'### {label} · {versions}',''])
        if hits['导入']:
            print(project,versions,len(hits['导入']),flush=True)
            purpose = {'occultism':'实体与方块实体动画：从实例缓存、控制器追到模型骨骼、附着物与发光渲染层。',
                       'theurgy':'炼金设备与物品：对照方块实体和手持物的模型、渲染器及运行状态动画。',
                       'epic-fight':'兼容适配：沿盔甲渲染器、骨骼与几何数据转换追查外部模型接入。角色动作由 Epic Fight 的动画器驱动。'}
            sections.extend([purpose.get(project,'按下列类型与调用点核对接入范围。'),''])
        for kind,title in [('导入','直接导入及关键符号行'),('示例','示例或测试'),('类名','完整类名字符串候选，按出现次数计'),('其他','待核对的代码提及'),('构建','构建脚本线索'),('元数据','版本属性、目录或加载器声明'),('格式','资源命名样本')]:
            if hits[kind]:
                sections.extend([f'**{title}**','',*['- '+item for item in hits[kind]],''])
    header = ['# GeckoLib 在主模组中的使用证据','',
              f"默认分支 {len(current)} 个项目；历史清单 1.21.1 共 {sum(r['mc']=='1.21.1' for r in historical)} 条、26.4 共 {sum(r['mc']=='26.4' for r in historical)} 条。按项目与提交合并为 {len(groups)} 行。排除社区移植、冲突快照和 GeckoLib 本库；多项目仓库仅扫描清单子目录。",'',
              '读法：先看直接导入，再按文件后的行号区分实现接口、类型引用、方法定义与调用。去除注释和字符串后查 Java、Kotlin、Scala、Groovy 的 `com.geckolib`、`software.bernie.geckolib` 或 `software.bernie.geckolib3` 导入；示例按路径分列。其他源码只计标识符提及。构建脚本可能只配置仓库或可选依赖；元数据记录声明，编译情况查构建结果。资源按 `.geo.json`、`.animation.json` 或 `.animation.json5` 文件名统计，实际使用的库查资源加载入口。','',
              '每个归档核验 SHA-256。注释外、双引号中完整的库限定名按字符串出现次数单独计数，可能与其他列重叠。命中后沿类名查反射调用；零命中时可补查扫描未覆盖的字符串拼接、动态表达式、传递依赖、未收录子模块和运行时加载。`head` 指默认分支快照，查历史版本时选对应提交，具体依赖以目标工程的解析结果为准。','',
              '## 从用途选项目','',
              '- 核对实战动作时，从服务端切招、同步刻追到控制器、附着层和实际姿势。确认片段覆盖目标时刻后，按[逐招时序表](../encounter-review.md#逐招时序表)检查迟加入、反制中断和死亡切换。',
              '- [Occultism](geckolib/occultism.md)：查 Afrit、StorageController 和发光层；比较默认分支的渲染状态与历史提交的骨骼处理。',
              '- [Theurgy](geckolib/theurgy.md)：查 CalcinationOven 和 Distiller，从运转条件、动画控制器追到两套渲染入口。',
              '- [Epic Fight](geckolib/epic-fight.md)：查 `compileOnly`、兼容模块与几何转换；角色动作切换另查 Epic Fight 的客户端动画器。',
              '- [Neo Origins](geckolib/neo-origins.md)：没有直接导入，但有双包名反射调用；按消息、替身实例和触发名排查。',
              '- 按用途核对配置：Immersive Portals 的 `enable_geckolib` 为 `false`；Mekanism 的相关配置用于数据生成；Malum 配置仓库。Cobblemon 与 Spectrum 命中资源文件名，需另查加载这些文件的代码。','',
              '## 提交覆盖','']
    if not current:
        header.insert(2,'**尚未扫描默认分支；仅供历史清单核对。**\n')
    target = here.parents[1]/'references/community/gecko-usage.md'
    target.write_text('\n'.join(header+summary+sections).rstrip()+'\n',encoding='utf8')
    print(len(current),len(historical),len(groups))


if __name__=='__main__':
    main()
