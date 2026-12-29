"""Review scope from requested work and changed artifacts (never execute project code)."""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import re
from pathlib import Path

if __package__:
    from .mc_prompt_scope import guide_tasks, motion_cues, narrow_edit
else:
    from mc_prompt_scope import guide_tasks, motion_cues, narrow_edit


# Scope candidates, not completion or exclusion decisions. File evidence is independent
# of prompt exclusions: even an unrequested change needs review.
_REQUESTS = {
    'build': r'构建|打包|编译|依赖|初始化工程|模组|gradle|build the mod|compile|package the mod',
    'item': r'物品|武器|装备|道具|法杖|魔杖|战锤|镰刀|锄头|弓箭|步枪|护甲|鞭子|(?:一把|一柄).{0,10}[剑刀枪斧弓镐杖]|\b(?:item|weapon|staff|sword|armor|armour|wand)s?\b',
    'block': r'方块|熔炉|矿石|\bblocks?\b',
    'entity': r'生物(?!群系)|怪物|怪兽|坐骑|巨人|首领|召唤兽|(?<!方块)实体|\b(?:boss|mob|entity|entities|creature)s?\b',
    'combat': r'攻击|受击|击退|伤害|战斗|命中|近战|格挡|连击|弹道|\b(?:damage|combat|attack|hitbox)\b',
    'worldgen': r'群系|地形|世界生成|自然生成|生成.{0,12}(?:矿脉|遗迹|村庄|地牢|结构)|\b(?:worldgen|world generation|biome|terrain)\b',
    'network': r'联机|多人|同步|发包|网络|数据包传输|\b(?:packet|network|multiplayer|sync)\b',
    'data': r'存档|读档|保存进度|持久化|配方|合成表|战利品|标签|掉落表|数据包(?!传输)|\b(?:nbt|recipe|loot|datapack|persistence|serialization)\b',
    'machine': r'机器(?!人)|管道|传送带|发电机|加工|输电|自动化|能量存储|\b(?:machine|generator|conveyor|automation)s?\b',
    'compat': r'兼容|联动|移植|迁移|可选依赖|\b(?:iris|optifine|compatibility|migrate|port to)\b',
    'client': r'游戏内|进游戏|客户端|实机|实测|渲染|\b(?:runclient|in.game|client|rendering)\b',
    'performance': r'性能|卡顿|掉帧|内存泄漏|耗时|帧率|\b(?:fps|tps|lag|performance|profiling)\b',
    'gameplay': r'玩法|交互|右键|左键|长按|冷却|效果持续|召唤|施法|技能|蓄力|寻路|指令|\b(?:gameplay|cooldown|summon|interaction|ability|right.click)\b',
    'construction': r'建造|搭建(?!工程|项目|环境)|建一座|盖一座|平整地面|蓝图施工|\bbuild (?:a |the )?(?:house|castle|tower|bridge)\b',
    'model': r'建模|模型|骨骼|blockbench|bbmodel|\bmodel(?:s|ing)?\b',
    'texture': r'贴图|纹理|图标|像素画|材质包|\b(?:uv|texture|icon|sprite)s?\b',
    'held_animation': r'持物动作|持物动画|甩臂|手臂映射|第一人称动作|挥[剑刀锄动舞击砍]|横扫|拉弓|换弹|举枪|甩鞭|拔刀|鞭子.{0,8}抽打|抽打.{0,8}鞭子|投掷(?!物|器|后)|扔石头|掷出|\b(?:reload animation|held animation|swing|throwing|melee animation)\b',
    'animation': r'动画|动作|待机|摆动|转身|起跳|扑翼|挥舞|\b(?:animation|animate|idle pose|walk cycle)s?\b',
    'vfx': r'特效|粒子|泛光|闪光|光束|射线(?!检测|追踪|判定)|激光|火球|冰束|法阵|法球|魔法球|能量球|爆炸|炸开|碎裂|拖尾|冲击波|\b(?:vfx|beam|laser|fireball|particles?|bloom|magic circle|energy orb|explosion)\b',
    'shader': r'着色器|光影包|后处理|空间扭曲|折射|\b(?:shader|glsl|opengl|framebuffer|post.processing)s?\b',
    'sound': r'音效|声音|配音|声效|拟音|\b(?:sound|audio|sfx)s?\b',
    'ui': r'界面|菜单|按钮|血条|进度条|\b(?:gui|ui|hud|menu|screen)\b',
}

_SOURCES = {
    'item': r'\b(?:ItemStack|ItemProperties|DeferredItem|ItemGroup|CreativeModeTab|Item)\b|extends \w+Item\b',
    'block': r'\b(?:Block|BlockState|BlockEntity|DeferredBlock)\b|extends \w+Block\b',
    'entity': r'\b(?:EntityType|LivingEntity|PathfinderMob|Monster|Mob|GoalSelector|EntityRenderer)\b|extends (?!Block)\w+Entity\b',
    'combat': r'DamageSource|DamageType|hurtServer|doHurtTarget|attackDamage|MeleeAttackGoal',
    'worldgen': r'worldgen|ConfiguredFeature|BiomeModifier|StructurePlacement|ChunkGenerator|PlacedFeature',
    'network': r'CustomPacketPayload|PayloadTypeRegistry|PacketDistributor|SimpleChannel|PlayNetworking|RegisterPayloadHandlers|StreamCodec|FriendlyByteBuf|sendToServer',
    'data': r'CompoundTag|SavedData|DataComponentType|RecipeSerializer|RecipeProvider|LootTable|NbtCompound|saveAdditional|readAdditionalSaveData|PersistentState',
    'machine': r'IEnergyStorage|EnergyStorage|EnergyContainer|IItemHandler|FluidTank|TransferTransaction|MachineBlockEntity',
    'compat': r'@Mixin\b|ModList\.get\(|isModLoaded\(|IrisApi',
    'client': r'net\.minecraft\.client\b|ClientModInitializer|Dist\.CLIENT|RenderSystem|PoseStack|MatrixStack',
    'model': r'GeoModel|ModelPart|LayerDefinition|MeshDefinition|TexturedModelData',
    'texture': r'DynamicTexture|NativeImage|TextureAtlasSprite',
    'held_animation': r'MappedItemRenderer|ItemInHandRenderer|RenderHandEvent|RenderArmEvent|HeldItemRenderer|renderArmWithItem|applyItemArmTransform|translateToHand|poseAvatar',
    'animation': r'AnimationController|AnimationState|RawAnimation|AnimationClip|KeyframeAnimation|setupAnim\(',
    'vfx': r'ParticleType|ParticleOptions|ParticleProvider|ParticleFactory|addParticle|spawnParticle|sendParticles|BeamRenderer|ParticleEffect|CooParticles',
    'shader': r'#\s*version\s+\d{3}|gl_(?:Position|FragColor|FragCoord|GlobalInvocationID)|glShaderSource|glCreateShader|ShaderInstance|ShaderProgram|registerShader|PostChain|\buniform\s+(?:sampler\w+|mat[234]|vec[234])\b',
    'sound': r'SoundEvent|SoundInstance|playSound|playLocalSound|SoundManager',
    'ui': r'GuiGraphics|DrawContext|AbstractContainerMenu|ScreenHandler|HudRenderCallback|extends \w*Screen\b',
    'gameplay': r'InteractionResult|ActionResult|useOn\(|onUse\(|registerCommands|MobEffectInstance|useTick\(',
    'performance': r'ProfilerFiller|startProfiling|FrameTimer',
}


def detect(prompt: str, files: list[Path], *, paths_only=False, physical=None) -> dict[str, list[str]]:
    """Return ordered domains with short provenance; input paths are caller-scoped."""
    found = {'core': ['通用交付复核']}

    def add(domain, reason):
        reasons = found.setdefault(domain, [])
        if reason not in reasons:
            reasons.append(reason)

    def scan(text, rules, source):
        for domain, pattern in rules.items():
            if hit := re.search(pattern, text, re.I):
                add(domain, f'{source}：{hit[0]}')

    if cues := motion_cues(prompt):
        add('animation', '需求：' + '、'.join(cues) + '；力度按需验 risk.force；仅用户明确要求验证流畅性时 sync --check risk.continuity')

    for clause in re.split(r'[，。；,;\n!?！？]', guide_tasks(prompt)):
        clause = re.split(r'不要|不做|不改|不用|无需|禁止|不需要|别加|\b(?:without|do not|no)\b', clause, flags=re.I)[0]
        if not clause.strip() or narrow_edit(clause):
            continue
        # A subject used as an asset's name does not request the whole feature.
        narrow = re.search(r'(?:只|仅)(?:需|要)?(?:修改|调整|改|做|换|画)|\bonly\b', clause, re.I)
        asset = re.search(r'图标|纹理|贴图|模型|建模|音效|动画|\b(?:icon|texture|model|sound|animation)\b', clause, re.I)
        if narrow and asset and re.search(r'和|以及|并|与|、|附带|带有|带.*(?:特效|动画)', clause):
            scan(clause, {k: _REQUESTS[k] for k in ('texture', 'model', 'animation', 'sound', 'ui', 'shader', 'vfx')}, '需求')
            if re.search(r'动画|动作', clause):
                scan(clause, {'held_animation': _REQUESTS['held_animation']}, '需求')
        if narrow and not re.search(r'和|以及|并|与|、', clause):
            target = re.search(r'(贴图|纹理|图标|音效|声音|模型)\s*$', clause)
            if target:
                scan(target[0], {k: _REQUESTS[k] for k in ('texture', 'sound', 'model')}, '需求')
                continue
        if narrow and re.search(r'伤害|冷却|数值|配方|掉落表|倍率|判定', clause) and not re.search(r'动画和|音效和|特效和', clause):
            scan(clause, {k: _REQUESTS[k] for k in ('combat', 'data', 'gameplay')}, '需求')
            add('gameplay', '需求：规则或数值')
            continue
        if asset and (narrow or asset.end() == len(clause.rstrip())) and not re.search(r'和|以及|并|附带|右键|长按|着色器|shader|发光|粒子特效', clause, re.I):
            scan(clause, {k: _REQUESTS[k] for k in ('model', 'texture', 'sound', 'animation', 'ui')}, '需求')
            if re.search(r'动画|animation', clause, re.I):
                scan(clause, {'vfx': _REQUESTS['vfx']}, '需求')
            if re.search(r'动画|animation', clause, re.I) and not re.search(r'只做飞行|离手后|枪机|滑套', clause):
                scan(clause, {'held_animation': _REQUESTS['held_animation']}, '需求')
                if re.search(r'法杖|手持|施法|投掷|持枪|第一人称|第三人称', clause):
                    add('held_animation', '需求：角色持用动画')
            continue
        if re.search(r'(?:只|仅)(?:改|做|调整|制作).*(?:粒子|特效|光效|泛光)', clause):
            add('vfx', '需求：视觉表现')
            scan(clause, {'shader': _REQUESTS['shader']}, '需求')
            continue
        scan(clause, _REQUESTS, '需求')
        if 'held_animation' not in found and re.search(_REQUESTS['item'], clause, re.I) and re.search(r'发射|施法|蓄力|射击|攻击|砸地|放出|持续放|投掷|开火|抽打|翻地', clause):
            add('held_animation', '需求：角色持用发力')

    for logical in files:
        # 路径语义、扩展名和输出均按正式名；仅打开文件时使用工作副本。
        path = (physical or {}).get(logical, logical)
        suffix = logical.suffix.lower()
        name = logical.name.lower()
        rel = logical.as_posix()
        if logical.is_absolute():
            # 外部直接调用检测器时，也不能把绝对路径或无关的上级目录当作产物线索。
            roots = {'src', 'resources', 'assets', 'data', 'shaderpacks'}
            start = next((i for i in reversed(range(len(logical.parts))) if logical.parts[i].lower() in roots),
                         max(1, len(logical.parts) - 3))
            rel = '/'.join(logical.parts[start:]) or logical.name
        key = '/' + rel.lower()
        origin = '产物：' + rel
        if suffix in {'.java', '.kt', '.kts', '.scala', '.groovy', '.gradle', '.jar'} or name in {'pom.xml', 'gradle.properties', 'fabric.mod.json', 'mods.toml', 'neoforge.mods.toml', 'gradle-wrapper.properties'}:
            add('build', origin)
        if suffix in {'.png', '.tga', '.webp', '.jpg', '.jpeg', '.aseprite'} or name.endswith('.png.mcmeta'):
            add('texture', origin)
        if suffix in {'.ogg', '.wav', '.mp3', '.flac'} or name == 'sounds.json':
            add('sound', origin)
        if suffix in {'.glsl', '.fsh', '.vsh', '.gsh', '.csh', '.frag', '.vert', '.comp', '.geom', '.tesc', '.tese', '.hlsl', '.wgsl'} or re.search(r'/(?:shaders|post_effect|shaderpacks)/', key):
            add('shader', origin)
        if name.endswith(('.geo.json', '.bbmodel', '.gltf', '.glb', '.obj')) or (suffix == '.json' and re.search(r'/(?:models|geo|geckolib/models)/', key)):
            add('model', origin)
        if name.endswith(('.animation.json', '.animations.json')) or '/animations/' in key:
            add('animation', origin)
        if '/particles/' in key or '/textures/particle/' in key:
            add('vfx', origin)
        if re.search(r'/(?:textures|assets/[^/]+)/(?:gui|hud|ui)/', key):
            add('ui', origin)
        if re.search(r'/data/[^/]+/(?:worldgen|structure|structures|dimension|dimension_type|biome_modifier|neoforge/biome_modifier)/', key):
            add('worldgen', origin)
        if re.search(r'/data/[^/]+/|/lang/[^/]+\.json$', key) or suffix in {'.nbt', '.mcfunction'}:
            add('data', origin)
        if suffix in {'.schem', '.schematic', '.litematic'}:
            add('construction', origin)
        if '.mixins.' in name or '/compat/' in key:
            add('compat', origin)
        if paths_only or suffix not in {'.java', '.kt', '.kts', '.scala', '.groovy', '.py', '.js', '.ts', '.json', '.bbmodel', '.mcfunction'} or not path.is_file():
            continue
        try:
            text = path.read_text(encoding='utf-8-sig')
        except (OSError, UnicodeError) as exc:
            add('core', f'{origin} 未读：{type(exc).__name__}，人工核对范围')
            continue
        if suffix not in {'.bbmodel', '.json'}:
            scan(text, _SOURCES, origin)
            continue
        if re.search(r'#\s*version\s+\d{3}|gl_FragColor|gl_Position', text):
            add('shader', origin + ' 内嵌着色器')
        if suffix == '.bbmodel' or 'animation' in name or '/animations/' in key or '"animations"' in text:
            try:
                obj = json.loads(text)
            except (ValueError, RecursionError):
                add('core', origin + ' 动画结构需人工复核')
                obj = {}
            if isinstance(obj, dict):
                if obj.get('animations'):
                    add('animation', origin)
                if obj.get('textures') and suffix == '.bbmodel':
                    add('texture', origin + ' 贴图引用')
            if re.search(r'mapped_arm|mappedArm|first_person|third_person|firstPerson|thirdPerson|\.fp"|\.tp"|"(?:arm_[lr]|[lr]_arm|right_arm|left_arm)"', text, re.I) and re.search(r'mapped|grip|staff|weapon|handheld|/item/|first_person|third_person|firstPerson|thirdPerson|\.fp"|\.tp"', key + ' ' + text, re.I):
                add('held_animation', origin + ' 持物臂或视角映射')

    include_related(found)
    return found


_CODE = {'.java', '.kt', '.kts', '.scala', '.groovy', '.js', '.ts', '.zs', '.glsl', '.vsh', '.fsh', '.frag', '.vert', '.comp', '.gsh', '.csh'}
PROGRAMS = _CODE | {'.py', '.mcfunction', '.jar'}
_VISUAL = {'shader', 'vfx', 'animation', 'held_animation', 'texture', 'model', 'ui'}
_CONTRACT = re.compile(r'\b(?:register\w*|(?:ResourceLocation|ResourceKey|Identifier)(?:\.\w+)?|\w*fieldOf|\w*SerialName|SerializedName|JsonProperty|\w*Codec|\w*(?:tag|nbt|compound|data)\s*\.\s*(?:put|get|contains|remove)\w*)\s*\(|\b(?:\w+_)?(?:ID|KEY|REGISTRY|SAVE|NBT|SERIAL|PACKET|STORAGE)(?:_\w+)?\s*=', re.I)
_DISPLAY = re.compile(r'\b(?:Component|Text)\.literal\(\s*"(?:\\.|[^"\\\n])*"\s*\)')
_INPUT = re.compile(r'\b(?:keyPressed|keyReleased|mouseClicked|mouseReleased|mouseDragged|consumeClick|isKeyDown|KeyMapping|KeyBinding|sendToServer|ClientPlayNetworking\.send)\s*\(')
_DRAW = re.compile(r'\b(?:draw\w*|render\w*|blit\w*|setShader\w*|addParticle|spawnParticle|sendParticles|setupAnim|setBounds|addRenderableWidget)\s*\(')
_LEX = re.compile(r'"""[\s\S]*?"""|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|//[^\n]*|/\*[\s\S]*?\*/|[;{}\n]')


def statements(text):
    """Split neighbouring calls even on one line; retain strings, ignore comments."""
    start, parts = 0, []
    for hit in _LEX.finditer(text):
        parts.append(text[start:hit.start()])
        word = hit[0]
        start = hit.end()
        if word.startswith('/'):
            parts.append(' ')
            continue
        parts.append(word)
        if word in (';', '{', '}', '\n'):
            yield ''.join(parts).strip()
            parts = []
    yield (''.join(parts) + text[start:]).strip()


def source_index(path, *, logical=None):
    """Store only statement fingerprints and signals, never a copy of project source."""
    suffix = (logical or path).suffix.lower()
    if suffix == '.bbmodel' and path.is_file():
        # 单改动作或几何时，已有贴图引用不应触发重新盲审。
        try:
            model = json.loads(path.read_bytes())
        except (ValueError, RecursionError):
            return None
        textures = model.get('textures') if isinstance(model, dict) else None
        return {'textures': hashlib.sha256(json.dumps(textures, sort_keys=True).encode()).hexdigest() if textures else None}
    if suffix not in _CODE or not path.is_file() or path.stat().st_size > 2**20:
        return None
    try:
        text = path.read_text(encoding='utf-8-sig')
    except UnicodeError:
        return None
    signals = {}
    order, presentation = [], []
    context = [set()]
    pending = set()
    for statement in statements(text):
        if not statement:
            continue
        presentation.append(_DISPLAY.sub('literal(<text>)', statement))
        # Do not interpret user-facing string contents as calls.
        code = _LEX.sub(lambda m: '""' if m[0][0] in "\"'" else m[0], statement)
        if statement == '}' and len(context) > 1:
            context.pop()
        tags = [k for k, pattern in _SOURCES.items() if re.search(pattern, code, re.I)]
        if re.search(_SOURCES['shader'], statement, re.I):
            tags.append('shader')
        if _CONTRACT.search(code) and '"' in code:
            tags.append('risk.compat')
        if _INPUT.search(code):
            tags.append('risk.client')
        if _DRAW.search(code) or 'shader' in tags:
            tags.append('risk.visual')
        if re.search(r'\b(?:partialTicks?|tickDelta|seekTime|frameTime)\b', code, re.I):
            tags.append('animation')
        if re.search(r'\b(?:playSound|playLocalSound|playStreamingMusic)\s*\(', code):
            tags.append('risk.audio')
        # Keep multiline argument changes tied to the consumer, not to all
        # other statements in the file. Distinguish identical lines by role.
        tags.extend(pending)
        if code.count('(') > code.count(')'):
            pending.update(t for t in tags if t.startswith('risk.'))
            if _CONTRACT.search(code):
                pending.add('risk.compat')
        elif ')' in code or code.endswith((';', '{', '}')):
            pending.clear()
        if statement.endswith('{'):
            context.append(context[-1] | {t for t in tags if t in {'risk.client', 'risk.visual'}})
        if statement != '}':
            tags.extend(context[-1])
        tags = sorted(set(tags))
        key = hashlib.sha256((statement + '\0' + ','.join(tags)).encode()).hexdigest()[:24]
        order.append(key)
        if tags:
            signals[key] = tags
    return dict(order=order, signals=signals, shape=hashlib.sha256('\n'.join(presentation).encode()).hexdigest())


MOTION = ('risk.force', 'risk.continuity')


def impacts(root, changed, baseline, tracked, *, motion=(), ingame=False, physical=None):
    """Return advisory domains separately from outcome risks on the actual delta."""
    candidates, risks = {}, {}
    motion_code = set()
    for name in sorted(changed):
        logical = Path(name)
        path = (physical or {}).get(name, root / name)
        if path.is_symlink() or name not in (physical or {}) and root not in path.resolve().parents:
            continue
        before, after = baseline.get(name), source_index(path, logical=logical)
        tags = set()
        model = logical.suffix.lower() == '.bbmodel'
        if model:
            textures = (after or {}).get('textures')
            if textures and (name in tracked or textures != (before or {}).get('textures')):
                tags.update(('texture', 'risk.texture'))
        elif before or after:
            a, b = (x or {'order': [], 'signals': {}} for x in (before, after))
            if before and after and a.get('shape') and a['shape'] == b['shape'] and name not in tracked:
                continue
            left, right = Counter(a['order']), Counter(b['order'])
            keys = set(left - right) | set(right - left)
            if not keys:  # rearrangement or explicit review of an existing file
                keys = set(left) | set(right)
            for item in (a, b):
                for key in keys:
                    tags.update(item['signals'].get(key, ()))
        if motion and tags.intersection({'risk.visual', 'animation', 'held_animation'}):
            motion_code.add(name)
        domains = detect('', [logical], paths_only=not model or before is not None, physical={logical: path})
        parts = {p.lower() for p in logical.parts}
        if 'texture' in domains and not model and path.is_file() and (
                name in tracked or 'textures' in parts or not parts.intersection({'docs', 'screenshots'})):
            tags.add('risk.texture')
        if 'lang' in parts and logical.suffix.lower() == '.json':
            domains.pop('data', None)
        if domains.keys() & _VISUAL:
            tags.add('risk.visual')
        if 'sound' in domains:
            tags.add('risk.audio')
        if 'data' in domains or logical.suffix.lower() in PROGRAMS and not domains.keys() & _VISUAL:
            tags.add('risk.result')
        for tag in sorted(tags):
            if tag.startswith('risk.'):
                risks.setdefault(tag, []).append(name)
            else:
                domains.setdefault(tag, []).append('差异：' + name)
        for tag, reasons in domains.items():
            if tag != 'core':
                candidates.setdefault(tag, []).extend(reasons)
    # 只给当前专项绑定相关输入，不因力度、动画或录像缺帧扩验流畅性。
    if motion and (ingame or motion_code):
        for key in motion:
            risks[key] = sorted(motion_code.union(risks.get('risk.visual', [])))
    include_related(candidates)
    return candidates, risks


def include_related(scope):
    """Apply the same dependencies to explicit and detected categories."""
    for parent, child in [('held_animation', 'animation'), ('machine', 'gameplay'), ('combat', 'gameplay')]:
        if parent in scope:
            reason = f'关联领域：{parent}'
            if reason not in scope.setdefault(child, []):
                scope[child].append(reason)
