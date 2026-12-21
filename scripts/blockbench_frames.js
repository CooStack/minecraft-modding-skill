// 在 Blockbench 桌面版的隔离工程内调用。只写新目录，全部帧完成后才写清单。
'use strict'
function renderFrames({model, clip, out, fps = 20, hits = [], scan, views = {front:[0,0,-1], side:[1,0,0], rear:[1,0.18,1]}, size = 512, previous, focus = [], crops, dense = false, surfaces = []}) {
    if (typeof Project === 'undefined' || !Project || !Modes.animate || !Animation.selected ||
        typeof THREE === 'undefined' || typeof THREE.WebGLRenderer !== 'function' || typeof require !== 'function' ||
        typeof Canvas.withoutGizmos !== 'function' || !Plugins.all.some(p => p.id === 'geckolib' && p.installed)) {
        throw Error('未渲染：在 Blockbench 桌面版打开工程并选中动画，核对 GeckoLib、动画模式和 WebGL 离屏渲染支持')
    }
    const fs = require('fs'), path = require('path'), crypto = require('crypto')
    const hash = (value, replacer) => crypto.createHash('sha256').update(JSON.stringify(value, replacer)).digest('hex')
    const rendererId = `${hash(renderFrames.toString())}/${Blockbench.version}/${THREE.REVISION}`
    const read = file => JSON.parse(fs.readFileSync(file, 'utf8'))
    const anim = Animation.all.find(a => a.name === clip)
    if (model !== 'geometry.' + Project.model_identifier || Format.id !== 'geckolib_model' || !anim ||
        !Cube.all.length || Project.elements.length !== Cube.all.length || Texture.all.length !== 1 ||
        Texture.all[0].error || !Cube.all.every(c => c.visibility && c.export && c.mesh?.geometry) ||
        Group.all.some(g=>!g.visibility || !g.export)) {
        throw Error(`核对模型：GeckoLib 工程需匹配 model=geometry.${Project.model_identifier} 和 clip=${clip}，加载单张贴图，所有元素须为方盒，方盒和组均须可见且启用导出`)
    }
    for (const cube of Cube.all) cube.mesh.geometry.computeBoundingBox()
    const directions = Object.entries(views)
    if (!directions.length || directions.some(([name,v]) => !/^[a-z][a-z0-9_-]*$/i.test(name) ||
        v.length !== 3 || !v.every(Number.isFinite) || !(Math.hypot(v[0],v[2]) > 0))) {
        throw Error('views 至少需要一个视角；名称以英文字母开头，仅含英文字母、数字、_ 或 -；方向用有限数值 [x,y,z]，x 和 z 至少一个非零')
    }
    if (!Number.isInteger(size) || size < 128 || size > 2048 || !Number.isInteger(fps) || fps < 1 || fps > 240 ||
        !(anim.length > 0 && anim.length <= 1000) || !path.isAbsolute(out)) {
        throw Error('size 须为 128–2048 的整数（像素），fps 须为 1–240 的整数（帧/秒），动画时长在 (0, 1000] 秒内，out 须为新目录的绝对路径')
    }
    const report = scan && read(scan)
    const motion = report?.clips[clip]
    if (report && (report.model !== model || !motion?.curves || !report.parts ||
        Object.keys(report.parts).length !== Cube.all.length || motion.loop !== (anim.loop==='loop') ||
        Math.abs(motion.frames.at(-1)-anim.length)>1e-8)) throw Error('扫描结果与当前模型或动画不符，请重新扫描')
    if (dense && !motion) throw Error('dense 加密采样需要 scan 指向当前动画的扫描报告')
    const staticRisks = surfaces.map(i=>{
        if (!Number.isInteger(i) || !report?.faces[i]) throw Error(`surfaces 静态面索引 ${i} 须对应 scan 报告中 faces 的整数下标，从 0 起`)
        const {pair,faces} = report.faces[i]
        return 'rest: ' + pair.map((p,j)=>p+faces[j]).join(' / ')
    })
    const prior = previous && read(previous)
    if (prior && (prior.clip !== clip || prior.model !== model)) throw Error('previous 清单的 model 和 clip 须与当前模型、片段一致')
    const keys = Object.values(anim.animators).flatMap(a => a.keyframes.map(k => k.time))
    const round = t => Math.round(t * 1e9) / 1e9
    const match = (arr,t) => arr.some(x => round(x) === t)
    const points = [0, anim.length, ...keys, ...hits, ...focus, ...(motion?.hits || []), ...(dense ? motion.samples : [])]
    if (!points.every(t => Number.isFinite(t) && t >= 0 && t <= anim.length)) {
        throw Error(`关键帧及事件时间须为 [0, ${anim.length}] 内的有限秒数，请核对 hits、focus 和 scan 的采样时刻`)
    }
    for (let i=1; i<anim.length*fps; i++) points.push(i/fps)
    const times = [...new Set(points.map(round))].sort((a,b) => a-b)
    if (motion && (motion.keys.some(t => !match(keys,t)) || keys.some(t => !match(motion.keys,round(t))))) {
        throw Error('扫描关键帧不匹配，重新导出并核对绑定')
    }
    const channels = []
    const eased = (u, easing='linear') => {
        if (easing==='linear') return u
        const base = x => easing.endsWith('sine') ? 1-Math.cos(x*Math.PI/2) : easing.endsWith('quad') ? x*x : x*x*x
        if (easing.startsWith('easeinout')) return u<0.5 ? base(2*u)/2 : 1-base(2*(1-u))/2
        return easing.startsWith('easeout') ? 1-base(1-u) : base(u)
    }
    if (motion) {
        let count = 0
        for (const [bone,tracks] of Object.entries(motion.curves)) {
            const group = Group.all.find(g=>g.name===bone), actor = anim.animators[group?.uuid]
            if (!actor || actor.rotation_global || !group.mesh.fix_rotation) throw Error(`scan 无法回放骨骼 ${bone}：核对骨骼绑定和初始姿态，全局旋转需另行验证`)
            for (const [channel,curve] of Object.entries(tracks)) {
                const frames = actor.keyframes.filter(k=>k.channel===channel).sort((a,b)=>a.time-b.time)
                const signs = channel==='rotation' ? [-1,-1,1] : [-1,1,1]
                if (!['rotation','position'].includes(channel) || curve.length!==frames.length || !frames.length ||
                    frames.some((k,i)=>k.interpolation!=='linear' || k.data_points.length!==1 || round(k.time)!==round(curve[i][0]) ||
                        !/^(linear|ease(in|out|inout)(sine|quad|cubic))$/.test(curve[i][2] ?? 'linear') ||
                        (k.easing || 'linear').toLowerCase()!==(curve[i][2] ?? 'linear') || k.easingArgs?.length ||
                        ['x','y','z'].some((axis,j)=>!(Math.abs(Number(k.data_points[0][axis])*signs[j]-curve[i][1][j])<1e-6)))) {
                    throw Error(`${bone}.${channel} 与导出轨道不符：核对关键帧时间、向量、插值和缓动参数`)
                }
                count += frames.length
                channels.push({actor,channel,curve,signs})
            }
        }
        if (count!==keys.length || typeof Animator.showDefaultPose!=='function') throw Error(`扫描与工程的关键帧数须一致（${count}/${keys.length}），回放需支持 Animator.showDefaultPose`)
    }
    const raw = Codecs.project.compile({raw:true})
    const base = hash([Blockbench.version, Project.model_identifier,raw.elements,raw.groups,raw.outliner,raw.resolution,
        Texture.all[0].canvas.toDataURL(),settings.shading.value,settings.brightness.value,Canvas.scene.children.find(c=>c.name==='lights')?.children.map(l=>[l.color?.getHex(),l.intensity,l.position.toArray()])],
        (key, value) => key === 'isOpen' ? undefined : value)
    const playback = !motion ? 'editor' : channels.some(({curve})=>curve.some(k=>k[2])) ? 'export-eased' : 'export-linear'
    const revision = hash([base,clip,anim.loop,anim.length,motion?.curves ?? raw.animations.find(a=>a.name===clip).animators])
    const original = Animation.selected, start = Timeline.time, playing = Timeline.playing
    const enabled = Animation.all.map(a=>a.playing)
    if (enabled.some((flag,i)=>flag && Animation.all[i]!==original) || Timeline.selected.length || Outliner.selected.length || Group.first_selected) {
        throw Error('请在副本中取消选中的关键帧、元素和组，并关闭动画叠加')
    }
    const begin = Date.now()
    const oldBackground = Canvas.scene.background
    const frames = [], cameras = {}, lenses = new Map()
    const seek = time => {
        Timeline.setTime(time)
        if (!motion) Animator.preview()
        else {
            // 逐轴重放已核对的导出轨道，只更新临时预览姿态。
            Animator.showDefaultPose()
            for (const {actor,channel,curve,signs} of channels) {
                const upper = curve.findIndex(([t])=>t>time)
                const [start,a] = curve[upper<0 ? curve.length-1 : Math.max(0,upper-1)]
                const [end,b,easing] = upper>0 ? curve[upper] : [start,a]
                const u = end>start ? eased((time-start)/(end-start),easing) : 0
                const value = signs.map((s,i)=>s*(a[i]+u*(b[i]-a[i])))
                if (channel==='rotation') actor.displayRotation(value)
                else actor.displayPosition(value)
            }
        }
        Canvas.scene.updateMatrixWorld(true)
        if (Math.abs(Timeline.time-time)>1e-7 || Animation.selected!==anim) throw Error(`时间轴未定位到 ${clip} 的 ${time} 秒，请核对选中片段和播放位置`)
        return hash(Cube.all.map(c=>c.mesh.matrixWorld.elements))
    }
    const bounds = camera => {
        const box = new THREE.Box3()
        for (const c of Cube.all) {
            const transform = new THREE.Matrix4().multiplyMatrices(camera.matrixWorldInverse,c.mesh.matrixWorld)
            box.union(c.mesh.geometry.boundingBox.clone().applyMatrix4(transform))
        }
        return box
    }
    let renderer, reused = 0
    fs.mkdirSync(out)
    try {
        if (playing) Timeline.pause()
        if (anim !== original) anim.select()
        if (motion) {
            Animator.showDefaultPose()
            Canvas.scene.updateMatrixWorld(true)
            for (const g of Group.all) g.children.filter(c=>c instanceof Cube).forEach((c,i)=>{
                const key = `${g.name}#${i+1}`, part = report.parts[key], m = c.mesh, b = m.geometry.boundingBox
                const center = b.getCenter(new THREE.Vector3()).applyMatrix4(m.matrixWorld).toArray()
                const half = b.getSize(new THREE.Vector3()).multiplyScalar(0.5).toArray()
                const axes = new THREE.Matrix3().setFromMatrix4(m.matrixWorld).elements
                if (!part || center.some((x,j)=>Math.abs((j ? x : -x)-part.center[j])>1e-4) ||
                    half.some((x,j)=>Math.abs(x-part.half[j])>1e-4) ||
                    axes.some((x,j)=>Math.abs(x*((j<3)===(j%3===0) ? 1 : -1)-part.axes[j%3][Math.floor(j/3)])>1e-4)) {
                    throw Error(`${key} 与扫描报告不符：核对方盒顺序、中心、尺寸和局部轴`)
                }
            })
        }
        for (const [name,dir] of directions) {
            const camera = new THREE.OrthographicCamera()
            camera.position.fromArray(dir).normalize().multiplyScalar(4096)
            camera.lookAt(0,0,0)
            camera.updateMatrixWorld(true)
            lenses.set(name,{camera,box:new THREE.Box3()})
            fs.mkdirSync(path.join(out,name))
        }
        for (const time of times) {
            const pose = seek(time)
            for (const {camera,box} of lenses.values()) box.union(bounds(camera))
            const ids = []
            motion?.risks.forEach((r,i)=>{if (r.start<=time && r.end>=time) ids.push(i)})
            const risks = staticRisks.concat(ids.slice(0,4).map(i=>{
                const r = motion.risks[i]
                return r.pair.join(r.kind==='center' ? ' → ' : ' × ') + (r.joint ? ' joint' : '')
            }))
            frames.push({time,pose,images:{},digests:{},risks,ids,key:match(keys,time),hit:match(hits,time)||match(motion?.hits||[],time),
                dense:match(focus,time) || (dense && !match(motion.frames,time))})
        }
        for (const [name,{camera,box}] of lenses) {
            const center = box.getCenter(new THREE.Vector3()), extent = box.getSize(new THREE.Vector3())
            const radius = Math.max(extent.x,extent.y)*0.56
            const spec = {direction:views[name],size,projection:'orthographic',background:'#777c83',
                brightness:settings.brightness.value,shading:settings.shading.value,
                left:center.x-radius,right:center.x+radius,top:center.y+radius,bottom:center.y-radius,near:0.1,far:8192}
            if (prior) {
                const old = prior.cameras[name]
                if (!old || ['direction','size','projection','background','brightness','shading'].some(k=>hash(old[k])!==hash(spec[k]))) {
                    throw Error(`previous 清单中缺少视角 ${name} 或镜头、光照条件已变，请统一取景后重渲染两版`)
                }
                Object.assign(spec,old)
            }
            cameras[name] = spec
            for (const field of ['left','right','top','bottom','near','far']) camera[field] = spec[field]
            camera.updateProjectionMatrix()
        }
        const canvas = document.createElement('canvas')
        canvas.width = canvas.height = size
        const ctx = canvas.getContext('2d')
        renderer = new THREE.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true})
        renderer.setSize(size,size)
        Canvas.scene.background = null
        const data = (file) => crypto.createHash('sha256').update(file).digest('hex')
        const oldFrames = new Map(prior?.frames.map(f=>[f.time,f]))
        for (const [index,frame] of frames.entries()) {
            if (seek(frame.time)!==frame.pose) throw Error(`${clip} 在 ${frame.time} 秒两次回放的姿态不同，检查混合或非确定性表达式`)
            for (const [name,{camera}] of lenses) {
                const {min,max} = bounds(camera)
                if (!(min.x>camera.left && max.x<camera.right && min.y>camera.bottom && max.y<camera.top &&
                    min.z > -camera.far && max.z < -camera.near)) throw Error(`视角 ${name} 在 ${frame.time} 秒裁切模型，请重新统一取景`)
                const file = `${name}/${String(index).padStart(5,'0')}.png`
                frame.images[name] = file
                const old = oldFrames.get(frame.time)
                let png
                if (prior?.base===base && prior.playback===playback && old?.pose===frame.pose &&
                    old.images[name]===file && prior.renderer===rendererId) {
                    png = fs.readFileSync(path.join(path.dirname(previous),file))
                    if (data(png)!==old.digests[name]) throw Error(`${file} 与 previous 清单的 SHA-256 不符，请核对原帧或重渲染`)
                    reused++
                } else {
                    let rendered = false
                    Canvas.withoutGizmos(()=>{
                        renderer.render(Canvas.scene,camera)
                        rendered = true
                    })
                    if (!rendered || renderer.getContext().isContextLost()) throw Error(`${file} 离屏渲染失败，检查绘制回调和 WebGL 上下文`)
                    ctx.clearRect(0,0,size,size)
                    ctx.drawImage(renderer.domElement,0,0)
                    const pixels = ctx.getImageData(0,0,size,size).data
                    if (!pixels.some((v,i)=>i%4===3 && v)) throw Error(`${file} 全透明，检查取景、方盒可见性和贴图`)
                    ctx.globalCompositeOperation = 'destination-over'
                    ctx.fillStyle = '#989ca1'
                    const ground = Math.round(size*camera.top/(camera.top-camera.bottom))
                    ctx.fillRect(0,ground,size,1)
                    const unit = Math.max(1,size*16/(camera.top-camera.bottom))
                    for (let x=size/2; x<size; x+=unit) {
                        ctx.fillRect(Math.round(x),ground,1,4)
                        ctx.fillRect(Math.round(size-x),ground,1,4)
                    }
                    ctx.fillStyle = cameras[name].background
                    ctx.fillRect(0,0,size,size)
                    ctx.globalCompositeOperation = 'source-over'
                    png = Buffer.from(canvas.toDataURL('image/png').split(',')[1],'base64')
                }
                frame.digests[name] = data(png)
                fs.writeFileSync(path.join(out,file),png,{flag:'wx'})
            }
        }
        if (new Set(frames.map(f=>f.pose)).size>1 && new Set(frames.map(f=>hash(f.digests))).size===1) {
            throw Error('姿势变化但所有画面相同，请检查视口')
        }
        const elapsedMs = Date.now()-begin
        const manifest = {model,clip,revision,base,renderer:rendererId,fps,loop:anim.loop==='loop',cameras,crops,frames,surfaces,
            elapsedMs,reused,source:report?.sha256,scanDigest:report && hash(report),
            playback,blockbench:Blockbench.version}
        fs.writeFileSync(path.join(out,'manifest.json'),JSON.stringify(manifest),{flag:'wx'})
        return {clip,frames:frames.length,views:directions.length,reused,elapsedMs,revision}
    } finally {
        Canvas.scene.background = oldBackground
        try {
            if (Animation.selected!==original) original.select()
            Animation.all.forEach((a,i)=>a.playing=enabled[i])
            Timeline.setTime(start)
            Animator.preview()
            if (playing) Timeline.start()
        } finally {
            renderer?.dispose()
            renderer?.forceContextLoss()
        }
    }
}
renderFrames
