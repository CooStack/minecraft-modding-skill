"""从 1.21.1 Mojmap 声明或调用查询 26.4 原版 Java 写法。"""
import argparse
from contextlib import ExitStack, closing
import json
import re
import sqlite3
import zlib

if __package__:
    from . import find_callers, mc_explain
else:
    import find_callers, mc_explain


MOVES = {
    'net.minecraft.resources.ResourceLocation': 'net.minecraft.resources.Identifier',
    'net.minecraft.ResourceLocationException': 'net.minecraft.IdentifierException',
    'net.minecraft.commands.arguments.ResourceLocationArgument': 'net.minecraft.commands.arguments.IdentifierArgument',
    'net.minecraft.util.ResourceLocationPattern': 'net.minecraft.util.IdentifierPattern',
    'net.minecraft.client.searchtree.ResourceLocationSearchTree': 'net.minecraft.client.searchtree.IdentifierSearchTree',
    'net.minecraft.world.entity.MobSpawnType': 'net.minecraft.world.entity.EntitySpawnReason',
    'net.minecraft.Util': 'net.minecraft.util.Util',
    'net.minecraft.client.renderer.RenderType': 'net.minecraft.client.renderer.rendertype.RenderType',
    'net.minecraft.client.gui.GuiGraphics': 'net.minecraft.client.gui.GuiGraphicsExtractor',
    'net.minecraft.client.particle.TextureSheetParticle': 'net.minecraft.client.particle.SingleQuadParticle',
    'net.minecraft.world.InteractionResultHolder': 'net.minecraft.world.InteractionResult',
}


def new_type(name):
    for old, new in MOVES.items():
        if name == old or name.startswith(old + '.'):
            return new + name[len(old):]
    return name


def type_key(value):
    return re.sub(r'\s+', '', value)


def method_parts(header, name):
    match = re.search(r'\b' + re.escape(name) + r'\s*\(', header)
    if not match:
        return None, [], header
    start = match.end() - 1
    end = find_callers.matching_delimiter(header, start, '(', ')')
    if end is None:
        return None, [], header
    params = find_callers.split_top_level(header[start+1:end])
    types = []
    for param in params:
        clean = re.sub(r'\bfinal\s+', '', find_callers.strip_annotations(param)).strip()
        types.append(re.sub(r'\s+[\w$]+$', '', clean))
    shape = header[:start] + '(' + ', '.join(types) + ')' + header[end+1:].rstrip(';')
    return types, [p.split()[-1] for p in params], re.sub(r'\s+', ' ', shape.replace('@Override ', '')).strip()


class Atlas:
    def __init__(self, stack, version):
        folder = mc_explain.directory(version)
        self.index, self.cards = [stack.enter_context(closing(mc_explain.readonly(folder / file)))
                                  for file in ('atlas.sqlite', 'behavior.sqlite')]
        meta = self.index.execute('SELECT version,digest FROM meta').fetchone()
        if not meta or meta[0] != version or meta != self.cards.execute('SELECT version,digest FROM meta').fetchone():
            raise ValueError(version + ' 源码索引与行为库版本或摘要不一致')
        self.digest = meta[1]
        self.cache = {}

    def owners(self, suffix):
        rows = self.cards.execute("SELECT DISTINCT owner FROM cards WHERE simple=? AND member='' ORDER BY owner",
                                  (suffix.split('.')[-1],))
        return [name for name, in rows if name == suffix or name.endswith('.' + suffix)]

    def declarations(self, owner):
        if owner in self.cache:
            return self.cache[owner]
        result = []
        rows = self.cards.execute('SELECT member,line,path,card FROM cards WHERE simple=? AND owner=? ORDER BY path,line',
                                  (owner.split('.')[-1], owner))
        files = {}
        for member, line, path, blob in rows:
            if path not in files:
                file, pkg, side, error = self.index.execute('SELECT id,pkg,side,syntax_error FROM files WHERE path=?', (path,)).fetchone()
                files[path] = dict(owner=owner, path=path, side=side, syntax_error=bool(error))
                fields = self.index.execute("SELECT name,line FROM symbols WHERE file=? AND kind='field' AND owner=?",
                                            (file, owner.removeprefix(pkg + '.')))
                for name, pos in fields:
                    result.append(dict(files[path], kind='field', name=name, line=pos, signature=name, types=None))
            header = zlib.decompress(blob).decode().split('\n', 1)[0].partition('签名：')[2]
            types, params, signature = method_parts(header, member) if member else (None, [], header)
            result.append(dict(files[path], kind='method' if member else 'class', name=member, line=line,
                               signature=signature, types=types, params=params, declaration=header))
        self.cache[owner] = sorted(result, key=lambda row: row['line'])
        return self.cache[owner]


def parse(source, target, owner):
    raw = target.strip().removesuffix(';').strip()
    symbol, paren, tail = raw.partition('(')
    symbol = symbol.strip().replace('$', '.')
    args = None
    if paren:
        masked = find_callers.mask_comments_and_literals(raw, 'java')
        start = raw.index('(')
        if find_callers.matching_delimiter(masked, start, '(', ')') != len(raw)-1:
            raise ValueError('target 只接受一条完整调用或声明；检查括号是否配对，右括号后只可附加分号')
        args = tail[:-1].strip()
    receiver = None
    if symbol.startswith('new ') and paren and not owner:
        suffix = symbol[4:].strip()
        name = suffix.split('.')[-1]
    elif '#' in symbol:
        suffix, name = symbol.split('#', 1)
        if owner or not name:
            raise ValueError('使用 类#成员 时须写明成员并省略 --owner；变量访问用 --owner 类 变量.成员')
    elif not paren and not owner and source.owners(symbol):
        suffix, name = symbol, ''
    else:
        prefix, _, name = symbol.rpartition('.')
        suffix = owner or prefix
        if owner:
            receiver = prefix or None
    if not suffix or not re.fullmatch(r'[\w.]+', suffix) or not re.fullmatch(r'\w*', name):
        raise ValueError('请指定 类、类#方法、类.方法(参数) 或用 --owner 补充变量类型')
    owners = source.owners(suffix)
    if not owners:
        raise ValueError('1.21.1 Mojmap 未找到类型 ' + suffix + '，变量调用请用 --owner 指定声明类')
    rows = [r for full in owners for r in source.declarations(full) if r['name'] == name]
    if paren:
        rows = [r for r in rows if r['kind'] == 'method']
        if '#' in symbol:
            wanted = [type_key(p) for p in find_callers.split_top_level(args)]
            rows = [r for r in rows if r['types'] is not None and list(map(type_key, r['types'])) == wanted]
            args = None
        else:
            count = find_callers.call_argument_count(masked, raw, start)
            rows = [r for r in rows if r['types'] is not None and (len(r['types']) == count or
                    (r['types'] and r['types'][-1].endswith('...') and count >= len(r['types'])-1))]
    elif any(r['kind'] == 'method' for r in rows) and any(r['kind'] == 'field' for r in rows):
        preferred = 'field' if '#' not in symbol and (receiver or name == 'isClientSide') else 'method'
        rows = [r for r in rows if r['kind'] == preferred]
    if not rows:
        raise ValueError('1.21.1 未命中该声明或重载，请查声明类和参数。# 后括号填类型，. 后括号填实参')
    return rows, receiver, args


def replacement(old):
    owner, name, types = old['owner'], old['name'], old['types']
    dest = new_type(owner)
    extra = ''
    note = ''
    if old['kind'] == 'field':
        if (owner, name) == ('net.minecraft.world.level.Level', 'isClientSide'):
            return dest, name, 'method', '', '读取逻辑侧请改用方法。'
        if (owner, name) == ('net.minecraft.world.entity.player.Inventory', 'selected'):
            return dest, 'getSelectedSlot', 'method', '', '仅适用于读取。写入请核对 setSelectedSlot 的槽位约束。'
    if old['kind'] != 'method':
        return dest, name, old['kind'], '', ''
    if name == owner.split('.')[-1]:
        name = dest.split('.')[-1]
    elif owner == 'net.minecraft.nbt.CompoundTag':
        defaults = {'getByte':'(byte) 0', 'getShort':'(short) 0', 'getInt':'0', 'getLong':'0L',
                    'getFloat':'0F', 'getDouble':'0.0', 'getBoolean':'false', 'getString':'""'}
        if name in defaults:
            extra = defaults[name]
            name += 'Or'
            note = '延用旧版缺值默认值。需要区分缺值时用同名 getter 处理 Optional。'
        elif name == 'getCompound':
            name += 'OrEmpty'
            note = '缺值时返回空标签，修改后需要显式写回。'
        elif name == 'getList':
            name = 'getListOrEmpty'
            note = '新版移除了元素类型参数，需按原约束逐项检查类型。'
        elif name == 'contains' and types == ['String', 'int']:
            note = '单参数 contains 只检查键是否存在。还需用对应类型的读取方法验证值。'
    elif owner == 'net.minecraft.core.Registry':
        if name in ('getHolder', 'getHolderOrThrow') and types and types[0].startswith('ResourceKey<'):
            dest = 'net.minecraft.core.HolderGetter'
        name = {'get':'getValue', 'getOrThrow':'getValueOrThrow', 'getHolder':'get',
                'getHolderOrThrow':'getOrThrow'}.get(name, name)
        if name in ('getValue', 'getValueOrThrow', 'get', 'getOrThrow'):
            note = 'getValue 系列取值，get 系列取 Holder。核对键类型和缺值分支。'
    elif owner == 'net.minecraft.world.level.Level' and name == 'getGameTime':
        dest = 'net.minecraft.world.level.LevelAccessor'
        note = 'Level 继承该默认方法。'
    elif owner == 'net.minecraft.world.level.Level' and name == 'getDayTime':
        name = 'getDefaultClockTime getOverworldClockTime'
        note = '根据需求选当前维度默认时钟或主世界时钟，二者含义不同。'
    elif owner == 'net.minecraft.world.entity.Entity' and name == 'getServer':
        dest = 'net.minecraft.world.level.Level'
        note = '从实体所在世界取服务器，结果可能为空。'
    elif owner == 'net.minecraft.world.entity.EntityType' and name == 'create' and types == ['Level']:
        extra = 'reason'
        note = '根据实际生成来源传入 EntitySpawnReason，仍需处理空结果。'
    elif owner == 'net.minecraft.world.InteractionResultHolder' and name in ('success', 'consume', 'pass', 'fail'):
        return dest, name.upper(), 'field', '', '适用于不替换手持栈的分支。若成功后要换栈，核对 Success.heldItemTransformedTo。'
    elif owner == 'net.minecraft.world.item.ItemStack' and name in ('save', 'parse', 'parseOptional'):
        dest = 'net.minecraft.world.level.storage.' + ('ValueOutput' if name == 'save' else 'ValueInput')
        name = 'store' if name == 'save' else 'read'
        note = '适用于已持有带注册表上下文的存档输入或输出。需选择存档键并核对空栈、缺值及原 NBT 结构。'
    elif owner == 'net.minecraft.client.renderer.RenderType' and 'static ' in old['signature']:
        dest = 'net.minecraft.client.renderer.rendertype.RenderTypes'
    elif owner in ('net.minecraft.world.entity.Entity', 'net.minecraft.world.entity.LivingEntity',
                   'net.minecraft.world.entity.player.Player') and name == 'hurt':
        name = 'hurtServer'
        note = '服务端要取得布尔结果需传 ServerLevel。客户端另查 hurtClient，旧同名入口已返回 void。'
    elif owner in ('net.minecraft.world.item.Item', 'net.minecraft.world.item.ItemStack') and name == 'use':
        note = '直接返回 InteractionResult。调用方改读成功结果，检查是否替换手持栈。'
    elif owner in ('net.minecraft.client.renderer.entity.EntityRenderer', 'net.minecraft.client.renderer.entity.LivingEntityRenderer') and name == 'render':
        name = 'extractRenderState submit'
        note = '分两步覆写，先从实体提取状态，再从状态提交绘制。'
    elif owner == 'net.minecraft.client.renderer.entity.ItemRenderer' and name == 'renderStatic':
        dest, name = 'net.minecraft.client.renderer.item.ItemModelResolver', 'updateForTopItem'
        note = '先更新 ItemStackRenderState，再提交绘制。'
    elif owner in ('net.minecraft.client.particle.Particle', 'net.minecraft.client.particle.SingleQuadParticle') and name == 'render':
        dest, name = 'net.minecraft.client.particle.SingleQuadParticle', 'extract'
        note = '仅适合四边形粒子，改写为提取状态，其他粒子需另查渲染路径。'
    else:
        name, note = {
            'net.minecraft.resources.ResourceLocation#isAllowedInResourceLocation': ('isAllowedInIdentifier', ''),
            'net.minecraft.resources.ResourceKey#location': ('identifier', ''),
            'net.minecraft.network.FriendlyByteBuf#readResourceLocation': ('readIdentifier', ''),
            'net.minecraft.network.FriendlyByteBuf#writeResourceLocation': ('writeIdentifier', '先将参数迁移为 Identifier，核对通信双方。'),
            'net.minecraft.server.level.ServerPlayer#serverLevel': ('level', ''),
            'net.minecraft.world.entity.Entity#getCommandSenderWorld': ('level', ''),
            'net.minecraft.world.item.ItemStack#getItemHolder': ('typeHolder', '检查空栈返回的引用。'),
            'net.minecraft.world.entity.player.Inventory#getSelected': ('getSelectedItem', '先保证选中槽位有效。'),
            'net.minecraft.world.entity.EntityType.Builder#build': ('build', '传入实体类型的注册键 ResourceKey<EntityType<?>>，复用注册时的键。'),
            'net.minecraft.world.item.Item#inventoryTick': ('inventoryTick', '只在服务端处理。EquipmentSlot 表示装备位，可为空；背包下标需另查。'),
            'net.minecraft.world.level.block.entity.BlockEntity#loadAdditional': ('loadAdditional', '改用 ValueInput，保留父类调用和旧存档键。'),
            'net.minecraft.world.level.block.entity.BlockEntity#saveAdditional': ('saveAdditional', '改用 ValueOutput，保留父类调用和旧存档键。'),
            'net.minecraft.client.gui.GuiGraphics#drawString': ('text', '改在界面提取阶段提交文字，核对返回值。'),
            'net.minecraft.client.gui.screens.Screen#render': ('extractRenderState', '改为提取界面状态，需重新核对鼠标与帧参数的来源。'),
            'net.minecraft.client.renderer.LevelRenderer#renderLevel': ('render', '重新核对世界渲染阶段和传入状态。'),
        }.get(owner + '#' + name, (name, ''))
    return dest, name, 'method', extra, note


def compare(target, old, receiver, args):
    dest, name, kind, extra, note = replacement(old)
    moved = (dest, name, kind) != (old['owner'], old['name'], old['kind'])
    names = name.split(' ')
    matches = [r for r in target.declarations(dest) if r['kind'] == kind and r['name'] in names]
    if not matches and dest != old['owner'] and name == old['name']:
        matches = [r for r in target.declarations(old['owner']) if r['kind'] == kind and r['name'] == name]
        moved = False
    if not matches and dest == old['owner'] and not target.declarations(dest):
        candidates = target.owners(dest.split('.')[-1])
        if len(candidates) == 1:
            possible = [r for r in target.declarations(candidates[0]) if r['kind'] == kind and r['name'] == name]
            if possible:
                return dict(status='possible_move', old=old, new=possible,
                            note='仅在其他包找到同名类型和声明，未确认迁移关系。')
    exact = []
    if kind == 'method':
        types = old['types'] or []
        expected = [re.sub(r'\bMobSpawnType\b', 'EntitySpawnReason', re.sub(r'\bResourceLocation\b', 'Identifier', t)) for t in types]
        if extra == 'reason':
            expected.append('EntitySpawnReason')
        elif extra:
            expected.append(old['name'][3:].lower() if old['name'] != 'getString' else 'String')
        elif dest == 'net.minecraft.world.level.storage.ValueOutput':
            expected = ['String', 'Codec<T>', 'T']
        elif dest == 'net.minecraft.world.level.storage.ValueInput':
            expected = ['String', 'Codec<T>']
        exact = [r for r in matches if r['types'] is not None and list(map(type_key, r['types'])) == list(map(type_key, expected))]
        if exact:
            matches = exact
        elif len(matches) > 1 and len(names) == 1:
            similar = [r for r in matches if r['types'] is not None and len(r['types']) == len(types)
                       and ('static ' in r['signature']) == ('static ' in old['signature'])]
            if similar:
                matches = similar
    if not matches:
        status = 'unresolved'
        note = '未找到对应声明，检查继承、重命名和索引覆盖范围。'
    elif len(names) > 1 and old['name'] == 'render':
        matches.sort(key=lambda r: names.index(r['name']))
        status = 'split'
    elif len(matches) > 1:
        status = 'candidates'
    elif moved:
        status = 'mapped'
    elif kind == 'field':
        status = 'name_only'
    elif (old['signature'] == matches[0]['signature'] and old['side'] == matches[0]['side']
          and not (old['syntax_error'] or matches[0]['syntax_error'])):
        status = 'same'
    else:
        status = 'changed'
    if kind == 'field' and matches and not note:
        note = '字段同名；另查类型和可见性。'
    result = dict(status=status, old=old, new=matches, note=note)
    if len(matches) != 1 or old['syntax_error'] or matches[0]['syntax_error']:
        return result
    new = matches[0]
    if kind == 'method' and not exact and not moved and not extra:
        result['note'] = note or '仅匹配到同名方法，参数不同，需核对用途和参数来源。'
        if not note or name == 'contains':
            return result
    if kind == 'class':
        result['example'] = new['owner']
    elif kind == 'field' and old['kind'] == 'method':
        result['example'] = dest.split('.')[-1] + '.' + name
    elif kind == 'method' and new['types'] is not None and not re.search(r'\bprivate\b', new['signature']):
        static = 'static ' in new['signature']
        simple = new['owner'].split('.')[-1]
        if name == simple:
            prefix = 'new ' + name
        else:
            obj = simple if static else receiver or new_type(old['owner']).split('.')[-1]
            if not static and not receiver:
                obj = obj[0].lower() + obj[1:]
            if old['owner'] == 'net.minecraft.world.entity.Entity' and name == 'getServer':
                obj += '.level()'
            prefix = obj + '.' + name
        if dest == 'net.minecraft.world.level.storage.ValueOutput':
            prefix, args = 'output.store', 'key, ItemStack.CODEC, ' + (receiver or 'itemStack')
        elif dest == 'net.minecraft.world.level.storage.ValueInput':
            prefix, args = 'input.read', 'key, ItemStack.CODEC'
        elif args is not None and (exact or (old['name'] == 'hurt' and name == 'hurtServer')):
            if extra:
                args += ', ' + extra
            if name == 'hurtServer' and old['name'] == 'hurt':
                args = 'serverLevel, ' + args
        else:
            values = new['params'].copy()
            if extra:
                values[-1] = extra
            args = ', '.join(values)
        result['example'] = f'{prefix}({args})'
    return result


def query(target, *, owner=None, changes=False, limit=6, offset=0):
    if limit <= 0 or offset < 0:
        raise ValueError(f'--limit 至少为 1（当前 {limit}），--offset 至少为 0（当前 {offset}）')
    with ExitStack() as stack:
        source, dest = Atlas(stack, '1.21.1'), Atlas(stack, '26.4')
        rows, receiver, args = parse(source, target, owner)
        ambiguous = len(rows) > 1
        if changes:
            if ambiguous or rows[0]['kind'] != 'class':
                raise ValueError('--changes 需要唯一类名，请指定全限定类名')
            rows = [r for r in source.declarations(rows[0]['owner']) if r['kind'] != 'class']
        results = [compare(dest, r, receiver, args) for r in rows]
        if changes:
            results = [r for r in results if r['status'] not in ('same', 'name_only')]
        if offset and offset >= len(results):
            raise ValueError(f'共 {len(results)} 条结果，--offset {offset} 已越界；从 --offset 0 重新查询')
        return dict(source='1.21.1', target='26.4', mapping='mojmap', digests=[source.digest, dest.digest],
                    ambiguous=ambiguous, total=len(results), truncated=offset+limit < len(results),
                    results=results[offset:offset+limit])


def show(data, offset):
    labels = {'same':'签名一致', 'name_only':'仅字段同名', 'changed':'声明变化', 'mapped':'迁移参考',
              'split':'分阶段改写', 'candidates':'多个候选', 'unresolved':'待核实', 'possible_move':'疑似移包'}
    print(f"1.21.1 Mojmap → 26.4 | {data['total']} 条 | 静态声明对照，需核对行为与调用环境")
    if data['ambiguous']:
        print('旧版匹配多项，请用全限定类名或 类#方法(参数类型) 缩小范围。')
    for result in data['results']:
        print(('[' + labels[result['status']] + '] ' + result.get('example', '')).rstrip())
        for tag, row in [('旧', result['old']), *(('新', r) for r in result['new'][:4])]:
            warning = ' 语法恢复' if row['syntax_error'] else ''
            print(f"  {tag} {row['owner']}:{row['line']} [{row['side']}{warning}] {row['signature']}")
        if len(result['new']) > 4:
            print('  另有', len(result['new']) - 4, '项，--json 查看全部候选')
        if result['note']:
            print(' ', result['note'])
    if data['truncated']:
        print('… --offset', offset + len(data['results']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', help='类、类#成员、类#方法(类型) 或 类.方法(实参)')
    parser.add_argument('--owner', help='变量调用的旧版声明类')
    parser.add_argument('--changes', action='store_true', help='按类列出需检查的旧版成员')
    parser.add_argument('--limit', type=int, default=6, help='每页条数，至少 1，默认 6')
    parser.add_argument('--offset', type=int, default=0, help='跳过的结果条数，从 0 开始')
    parser.add_argument('--json', action='store_true', help='输出 JSON，含本页每项的全部候选与两版源码摘要')
    args = parser.parse_args()
    try:
        data = query(args.target, owner=args.owner, changes=args.changes, limit=args.limit, offset=args.offset)
    except (ValueError, sqlite3.Error, zlib.error) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    else:
        show(data, args.offset)


if __name__ == '__main__':
    main()
