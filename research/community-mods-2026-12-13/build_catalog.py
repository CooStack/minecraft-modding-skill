import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode


ROOT = Path(__file__).resolve().parent
RAW = Path(sys.argv[1])
CUTOFF = datetime.fromisoformat('2026-12-13T18:28:01+08:00')
MINECRAFT = ['1.21.1', '26.1', '26.1.1', '26.1.2', '26.2', '26.3', '26.4']
LOADERS = {'fabric', 'neoforge', 'forge', 'quilt'}
CATEGORIES = {'technology': '科技', 'magic': '魔法', 'adventure': '冒险', 'mechanics': '机制'}
CHANNELS = {'release': 2, 'beta': 1, 'alpha': 0}
MANIFEST_URL = 'https://piston-meta.mojang.com/mc/game/version_manifest_v2.json'
MR = 'https://api.modrinth.com/v2'

# 本体与移植合并展示，但保留各自的发行、源码和受众指标。
VARIANTS = {'farmers-delight': ['farmers-delight', 'farmers-delight-refabricated']}
OVERRIDES = {
    'create': ('MIT', 'https://github.com/Creators-of-Create/Create/blob/mc1.21.1/dev/LICENSE.md', '代码 MIT；assets 目录保留权利。'),
    'ae2': ('LGPL-3.0；API MIT', 'https://github.com/AppliedEnergistics/Applied-Energistics-2#license', '代码与 API 分开授权；模型／贴图含非商业约束，不作为可复用模型贴图。'),
    'aether': ('LGPL-3.0', 'https://github.com/The-Aether-Team/The-Aether#scroll-license-information', '仅纳入开源代码；资源另有许可。'),
    'twilight-forest': ('LGPL-2.1-or-later', 'https://github.com/TeamTwilight/twilightforest#licensing', '仅仓库明列的 Java 目录适用 LGPL；其他内容不视为开源。'),
    'anvilcraft': ('LGPL-3.0-only', 'https://github.com/Anvil-Dev/AnvilCraft', '代码 LGPL；非代码资产默认保留权利。'),
    'enderscape': ('MIT', 'https://github.com/Penumbra-MC/Enderscape/wiki/FAQ', '仅代码 MIT；资产保留权利。'),
    'cobblemon': ('MPL-2.0', 'https://gitlab.com/cable-mc/cobblemon', '仅索引代码和扩展入口；第三方 IP、模型与素材权利不随代码许可转移。'),
    'farmers-delight': ('MIT', 'https://github.com/vectorwing/FarmersDelight/blob/1.21/LICENSE', '本体作者说明 MIT 涵盖其代码与资产；移植新增素材另核。'),
    'farmers-delight-refabricated': ('MIT', 'https://api.modrinth.com/v2/project/farmers-delight-refabricated', 'Modrinth 项目许可；本体与移植不共用分支或依赖坐标。'),
    'eternal-starlight': ('MIT', 'https://github.com/LeoMinecraftModding/eternal-starlight/blob/1.21.1-arch/LICENSE', '分支根 MIT；复用具体资源前检查资产目录内的例外和来源。'),
    'techreborn': ('MIT', 'https://github.com/TechReborn/TechReborn/blob/26.4/LICENSE.md', '26.4 分支根 MIT；复用具体资源前检查资产目录内的例外和来源。'),
    'integrated-dynamics': ('MIT', 'https://github.com/CyclopsMC/IntegratedDynamics/tree/master-26#license', '仓库说明代码及图像采用 MIT；提取文件前须逐项核对来源与许可例外。'),
    'toil-and-trouble': ('MIT', 'https://github.com/cassiancc/Toil-and-Trouble#license', '仓库声明 MIT，沿用其内容须保留署名及许可证。'),
    'enhancedvisuals': ('LGPL；版本待核', f'{MR}/project/enhancedvisuals', '发行平台标 LGPL-2.1-only、仓库元数据为 LGPL-3.0；核实目标发行版本许可前只供阅读，禁止复制。'),
    'playerrevive': ('LGPL；版本待核', f'{MR}/project/playerrevive', '发行平台标 LGPL-2.1-only、仓库元数据为 LGPL-3.0；核实目标发行版本许可前只供阅读，禁止复制。'),
}

ASSETS = {
    'farmers-delight': ('https://github.com/vectorwing/FarmersDelight/tree/1.21/src/main/resources/assets/farmersdelight', '1.21', ['models', 'textures'], '案板、烹饪器具及食物模型与贴图的搭配。', 'https://github.com/vectorwing/FarmersDelight/discussions/946'),
    'eternal-starlight': ('https://github.com/LeoMinecraftModding/eternal-starlight/tree/1.21.1-arch/common/src/main/resources/assets/eternal_starlight', '1.21.1-arch', ['models', 'textures'], '方块／物品模型和贴图，另有独立 shaders 目录用于查阅效果边界。', None),
    'techreborn': ('https://github.com/TechReborn/TechReborn/tree/26.4/src/main/resources/assets/techreborn', '26.4', ['textures'], '按机器贴图辨认运行状态；该目录不含模型，模型路径需另查。', None),
}

ADDON = {
    'create': ('project_docs', 'https://wiki.createmod.net/', '先确认需求是配方／标签、Ponder 场景，还是新增旋转机械。后两者先核目标 API 和依赖，避免直接绑定内部实现。'),
    'ae2': ('public_api_hint', 'https://guide.appliedenergistics.org/1.19.2/api', '先区分加工样板与真正的存储／网络扩展。示例文档是旧版，仅定位概念；目标版本查 appeng.api 与对应发行 tag。'),
    'farmers-delight': ('data_pack_hint', 'https://github.com/vectorwing/FarmersDelight/wiki', '只新增菜谱先检查烹饪锅／案板配方与标签；只有新增交互才查 Java，分别对 NeoForge 本体和 Fabric 移植验证。'),
    'cobblemon': ('data_pack_hint', 'https://wiki.cobblemon.com/', '先判断需求是独立的物种／生成数据、外观资源，还是对战规则。实现与素材的授权分别审查。'),
    'neo-origins': ('data_pack_hint', 'https://github.com/cyberday1/neoorigins', '优先查种族、能力和条件的数据扩展；同名 Origins 扩展须按目标版本核对数据格式和加载条件。'),
    'epic-fight': ('extension_discovery', 'https://github.com/Yesssssman/epicfightmod', '先区分武器兼容数据与技能／动作扩展，再核目标 tag 的公开入口与动作资源契约。'),
    'anvilcraft': ('data_pack_hint', 'https://github.com/Anvil-Dev/AnvilCraft', '新增铁砧砸击工艺优先查配方序列化和数据样例；不要直接复用保留权利的模型和纹理。'),
    'integrated-dynamics': ('extension_discovery', 'https://github.com/CyclopsMC/IntegratedDynamics', '先区分新增方面、运算符和目标机器接口，再按版本验证注册及必需依赖。'),
    'occultism': ('data_pack_hint', 'https://github.com/klikli-dev/occultism', '新增仪式先定位配方和标签；需要新灵体行为时再检查扩展点、所有权和同步。'),
    'toil-and-trouble': ('data_pack_hint', 'https://github.com/cassiancc/Toil-and-Trouble#features', '新增炼药锅工艺优先用数据配方，核对锅的专用配方与原版酿造后备规则。'),
}

VIDEO_ROWS = '''create|1.21.1|联动实机|BV1vW54zQEtb|隐藏式可拓展仓库＋自动合成单元（Create 6.0.4）
mekanism|1.21.1|整合包实况|BV12DRdYmECp|盐水锅炉产锂与输导矩阵
ae2|1.21.1|整合包实况|BV1T6ZiYvEvu|数字化存储与自动化
anvilcraft|1.21.1|AE2 联动实机|BV1DHkDzEE3S|接入 AE 下单的铁砧工艺方块序列装配
modern-industrialization||本体入门|BV1VR4y1E7DR|Modern Industrialization Part.1
modern-industrialization||整合包实况|BV16Gap6LEZE|一口气速通现代工业化，做出量子电路板
pneumaticcraft-repressurized|1.21.1|整合包实况|BV1H8ZAYAE7C|气动工艺起步、制作装备
malum||单模组展示|BV1DY4y1C7Rp|Malum 灵灾：在 Minecraft 中成为黑魔法师
aether||本体及附属实况|BV16UR1YuEsn|完全焕然一新的天堂你见过吗
twilight-forest|1.21.1|生存实况|BV1ShkpzBE4m|让暮色森林升起太阳
cobblemon|1.21.1|整合包实况|BV1wKQ6YXEgB|空岛奇遇：Cobblemon 1.6.1
deeperdarker||整合包实况|BV1ZBDvYhEox|幽匿病毒整合包 EP2
yungs-better-dungeons||结构展示|BV129speaEbv|YUNG 的更好的地下城展示视频
farmers-delight|1.20.1|本体玩法展示|BV1berXBNE74|农夫乐事：烹饪锅、煎锅、案板
farmers-delight|1.21.1|Fabric 移植的多模组实况|BV1qPHazxEW6|隐居山谷 02
epic-fight||附属联动实机|BV1tw1PBqEqR|天神剑技：武器招式全演示
combat-roll||多模组合集|BV1NP411S7WW|合集含 Combat Roll；飞行滚筒是另一模组'''


def load(name):
    return json.loads((RAW / name).read_text(encoding='utf-8'))


def parse_date(text):
    return datetime.fromisoformat(text.replace('Z', '+00:00'))


projects = {p['slug']: p for p in load('projects.json')}
for slug in ('enderscape', 'neo-origins', 'additional-enchanted-miner', 'embers-and-icicles', 'toil-and-trouble'):
    projects[slug] = load(f'{slug}-extra.json')

videos = {}
for line in VIDEO_ROWS.splitlines():
    mod, game, kind, bv, title = line.split('|')
    videos.setdefault(mod, []).append({'title': title, 'url': f'https://www.bilibili.com/video/{bv}/',
                                      'locale': 'zh-CN', 'kind': kind, 'game_version': game or None})


def release_rows(slug, project):
    # 每个精确游戏版本、加载器保留最优频道的最近构建，最终合并使用同一 JAR 的键。
    best = {}
    versions = load(f'{slug}-files.json')
    for rec in versions:
        date = parse_date(rec['date_published'])
        if date > CUTOFF or not any(f['filename'].lower().endswith('.jar') and 'sources' not in f['filename'].lower() for f in rec['files']):
            continue
        rank = (CHANNELS[rec['version_type']], date, rec['id'])
        for game in set(rec['game_versions']) & set(MINECRAFT):
            for loader in set(rec['loaders']) & LOADERS:
                key = (game, loader)
                if key not in best or rank > best[key][0]:
                    best[key] = (rank, rec)
    picks = {}
    for (game, loader), (_, rec) in sorted(best.items(), key=lambda pair: (MINECRAFT.index(pair[0][0]), pair[0][1])):
        rid = rec['id']
        if rid not in picks:
            picks[rid] = dict(id=rid, mod_version=rec['version_number'], channel=rec['version_type'],
                              published_at=rec['date_published'], platform='modrinth',
                              url=f'https://modrinth.com/mod/{slug}/version/{rid}',
                              evidence_url=f'{MR}/version/{rid}', coverage={})
        picks[rid]['coverage'].setdefault(game, []).append(loader)
    assert picks, slug
    return list(picks.values())


def source(slug, url):
    path = RAW / f'{slug}-git.json'
    payload = json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}
    if slug == 'cobblemon':
        payload = load('cobblemon-gitlab-extra.json')
        return {'git_url': url, 'host': 'gitlab', 'stars': payload['star_count'],
                'metric_url': 'https://gitlab.com/api/v4/projects/cable-mc%2Fcobblemon?license=true',
                'default_branch': payload.get('default_branch')}
    api = 'https://api.github.com/repos/' + url.split('github.com/', 1)[1].rstrip('/')
    count = payload.get('stargazers_count')
    if count is None:
        html = RAW / f'{slug}-source.txt'
        match = re.search(r'"stargazerCount":(\d+)', html.read_text(encoding='utf-8')) if html.is_file() else None
        count = int(match[1]) if match else None
        api = url
    return {'git_url': payload.get('html_url', url), 'host': 'github', 'stars': count,
            'metric_url': api, 'default_branch': payload.get('default_branch')}


def make_variant(slug):
    project = projects.get(slug)
    if slug == 'twilight-forest':
        url = 'https://github.com/TeamTwilight/twilightforest'
        src = source(slug, url)
        platform_url = 'https://www.curseforge.com/minecraft/mc-mods/the-twilight-forest'
        return {'id': slug, 'project_url': platform_url, 'source': src,
                'license': dict(zip(('code', 'evidence_url', 'scope_note'), OVERRIDES[slug])),
                'downloads': None, 'followers': None, 'project_metadata_url': platform_url,
                'releases': [dict(id='7371728', mod_version='4.8.3260', channel='release',
                                  published_at='2025-12-24', platform='curseforge',
                                  url=f'{platform_url}/files/7371728', evidence_url=f'{platform_url}/files/7371728',
                                  coverage={'1.21.1': ['neoforge']})]}
    assert project and project['source_url'], slug
    src = source(slug, project['source_url'])
    lic = project['license']
    metadata_url = f"{MR}/project/{project['id']}"
    override = OVERRIDES.get(slug)
    code, evidence, scope = override or (lic['id'], lic.get('url') or metadata_url,
                                         '发行项目标注开放许可；未单独审查模型、贴图及第三方资源。')
    assert not code.startswith('LicenseRef'), (slug, code)
    return {'id': slug, 'project_url': f'https://modrinth.com/mod/{slug}', 'source': src,
            'license': {'code': code, 'evidence_url': evidence, 'scope_note': scope,
                        'listing_label': lic['id']},
            'downloads': project['downloads'], 'followers': project['followers'],
            'project_metadata_url': metadata_url, 'releases': release_rows(slug, project)}


def make_record(spec):
    slug = spec['id']
    variants = [make_variant(s) for s in VARIANTS.get(slug, [slug])]
    coverage = {}
    for v in MINECRAFT:
        found = [r['channel'] for p in variants for r in p['releases'] if v in r['coverage']]
        if found:
            coverage[v] = 'release' if 'release' in found else 'prerelease_only'
    asset = ASSETS.get(slug)
    addon = ADDON.get(slug)
    return dict(id=slug, name=spec['name'], category=spec['category'], priority=spec['priority'],
                feature=spec['feature'], study_question=spec['study_question'],
                tags=spec['tags'].split(','), coverage=coverage, variants=variants,
                videos=videos.get(slug, []),
                asset_refs=[dict(url=asset[0], ref=asset[1], kinds=asset[2], note=asset[3],
                                 upstream_scope_url=asset[4], license='MIT',
                                 license_url=variants[0]['license']['evidence_url'],
                                 review_level='directory_and_root_license')] if asset else [],
                addon_route=dict(kind=addon[0], entry_url=addon[1], hint=addon[2], verified_compatibility=False)
                if addon else None)


def compact(rec, links=False):
    values = []
    for game, status in rec['coverage'].items():
        p, r = next((p, r) for p in rec['variants'] for r in p['releases']
                    if game in r['coverage'] and (status != 'release' or r['channel'] == 'release'))
        value = f"[{game}]({r['url']})" if links else game
        values.append(value + ('†' if status == 'prerelease_only' else ''))
    return '、'.join(values)


def save(name, text):
    (ROOT / name).write_text(text, encoding='utf-8', newline='\n')


with (ROOT / 'curation.tsv').open(encoding='utf-8', newline='') as stream:
    records = [make_record(row) for row in csv.DictReader(stream, delimiter='\t')]
def stars(rec):
    return rec['variants'][0]['source']['stars']


records.sort(key=lambda rec: (list(CATEGORIES).index(rec['category']), rec['priority'] != 'featured',
                             -(stars(rec) if stars(rec) is not None else -1), rec['id']))
assert len({r['id'] for r in records}) == len(records)
assert all(r['coverage'] for r in records)
save('catalog.jsonl', ''.join(json.dumps(row, ensure_ascii=False, separators=(',', ':')) + '\n' for row in records))

with (ROOT / 'index.tsv').open('w', encoding='utf-8', newline='') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['id', 'category', 'priority', 'name', 'github_stars', 'gitlab_stars', 'exact_versions', 'tags', 'asset_kinds', 'has_addon_route'])
    for r in records:
        host = r['variants'][0]['source']['host']
        writer.writerow([r['id'], r['category'], r['priority'], r['name'], stars(r) if host == 'github' else '',
                         stars(r) if host == 'gitlab' else '', compact(r), ','.join(r['tags']),
                         ','.join(a for asset in r['asset_refs'] for a in asset['kinds']), str(bool(r['addon_route'])).lower()])

out = ['# Minecraft Java 开源模组清单', '',
       f"截止 {CUTOFF.isoformat()}。共 **{len(records)}** 个去重项目。按玩法分类，优先阅读项排在各类前面；Star 记录各仓库在采集时的关注度。",
       '', '版本逐个链接到代表构建。† 表示该精确游戏版本仅确认有 Alpha/Beta 模组文件；其他加载器与发行状态见 JSONL。`—` 表示没有已收录证据。部分模型／纹理另有限制，须与代码分开核对许可。', '']
for cat, name in CATEGORIES.items():
    out += [f'## {name}类', '', '| 模组 | 已确认版本 | Git / Stars / 代码许可 | 玩法看点 | 国内演示 |',
            '|---|---|---|---|---|']
    for r in (r for r in records if r['category'] == cat):
        vids = '；'.join(f"[{a['title']}]({a['url']})（{a['game_version'] or '版本未确认'}，{a['kind']}）" for a in r['videos']) or '—'
        repos = []
        for v in r['variants']:
            s = v['source']
            label = 'GitLab' if s['host'] == 'gitlab' else 'GitHub'
            if len(r['variants']) > 1:
                label += ' · Fabric 移植' if v['id'].endswith('refabricated') else ' · 本体'
            star_label = f"{s['stars']}★" if s['stars'] is not None else 'Star 未取到'
            repos.append(f"[{label}]({s['git_url']}) {star_label} · [{v['license']['code']}]({v['license']['evidence_url']})")
        out.append(f"| {r['name']} | {compact(r, links=True)} | {'；'.join(repos)} | {r['feature']} | {vids} |")
    out += ['']

out += ['## 模型与贴图入口', '', '| 模组 | 参考范围 | 目录及许可 |', '|---|---|---|']
for r in records:
    for a in r['asset_refs']:
        out.append(f"| {r['name']} | {a['note']} | [资源目录（{a['ref']}）]({a['url']}) · [{a['license']}]({a['license_url']}) |")
out += ['', '上表定位渲染资源；查找可编辑工程时另搜 `.bbmodel`。复用模型／纹理前须检查对应文件的许可例外与第三方来源。', '', '## 附属开发入口', '', '| 模组 | 先查什么 |', '|---|---|']
for r in records:
    a = r['addon_route']
    if a:
        out.append(f"| {r['name']} | [入口]({a['entry_url']})：{a['hint']} |")
save('LIST.md', '\n'.join(out) + '\n')

manifest = load('mojang-extra.json')
games = {v['id']: v['releaseTime'] for v in manifest['versions'] if v['id'] in MINECRAFT and v['type'] == 'release'}
assert set(games) == set(MINECRAFT)
summary = dict(schema_version=1, observed_on='2026-12-13', timezone='Asia/Shanghai',
               evidence_cutoff=CUTOFF.isoformat(), minecraft_manifest_url=MANIFEST_URL,
               minecraft_releases={g: games[g] for g in MINECRAFT}, count=len(records),
               category_counts=dict(Counter(r['category'] for r in records)),
               counts_by_version={g: sum(g in r['coverage'] for r in records) for g in MINECRAFT},
               prerelease_only_counts={g: sum(r['coverage'].get(g) == 'prerelease_only' for r in records) for g in MINECRAFT},
               mods_with_cn_video=sum(bool(r['videos']) for r in records),
               mods_with_asset_refs=sum(bool(r['asset_refs']) for r in records),
               mods_with_addon_route=sum(bool(r['addon_route']) for r in records),
               discovery_url=f'{MR}/search?' + urlencode({'index': 'follows', 'limit': 40}),
               excludes=['closed_or_unresolved_source_license', 'no_matching_published_mod_jar',
                         'snapshots_and_release_candidates_as_game_versions', 'pure_performance_or_library_only'])
save('summary.json', json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(summary, ensure_ascii=False, separators=(',', ':')))
