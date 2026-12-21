"""用模拟视口验证渲染前置条件与失败恢复。"""

from pathlib import Path
import shutil
import subprocess

import pytest


@pytest.mark.skipif(not shutil.which('node'), reason='缺少 Node，离屏脚本防护未测')
def test_frame_guard_and_interrupted_render(tmp_path):
    script = Path(__file__).resolve().parents[1] / 'scripts/blockbench_frames.js'
    probe = r"""
const fs = require('node:fs'), assert = require('node:assert/strict'), path = require('node:path')
const render = eval(fs.readFileSync(process.argv[1], 'utf8'))
const run = opts=>render({model:'geometry.kite',clip:'turn',out:path.resolve('frames'),...opts})
let Project
assert.throws(()=>run(),/未渲染/)
const geometry = {computeBoundingBox(){},boundingBox:{clone(){return this},applyMatrix4(){return this}}}
const cube = {visibility:true,export:true,mesh:{geometry,matrixWorld:{elements:[0]}}}
Project = {model_identifier:'kite',elements:[cube]}
const Format = {id:'geckolib_model'}
const Modes = {animate:true}, Blockbench = {version:'test'}, Plugins = {all:[]}
const Cube = {all:[cube]}, Texture = {all:[{canvas:{toDataURL:()=>''}}]}
const Group = {all:[]}, Outliner = {selected:[]}, settings = {shading:{value:true},brightness:{value:1}}
const start = {playing:true,select(){Animation.selected=this}}, poses=[]
const turn = {name:'turn',length:1,loop:'once',animators:{},playing:false,select:start.select}
const Animation = {all:[start,turn],selected:start}
const Timeline = {selected:[],time:0.6,playing:true,setTime(t){this.time=t},pause(){this.playing=false},start(){this.playing=true}}
const Animator = {preview(){poses.push(Timeline.time)}}
const Codecs = {project:{compile:()=>({animations:[turn]})}}
const Canvas = {scene:{children:[],background:'original',updateMatrixWorld(){}},withoutGizmos(cb){cb()}}
const document = {createElement:()=>({getContext:()=>({})})}
let disposed = false, lost = false
const THREE = {
    WebGLRenderer:class {setSize(){} render(){throw Error('interrupt')} dispose(){disposed=true} forceContextLoss(){lost=true}},
    OrthographicCamera:class {
        position={fromArray:()=>({normalize:()=>({multiplyScalar(){}})})}
        lookAt(){} updateMatrixWorld(){} updateProjectionMatrix(){}
    },
    Box3:class {
        min={x:-1,y:-1,z:-4097};max={x:1,y:1,z:-4095}
        union(){} getCenter(){return {x:0,y:0}} getSize(){return {x:2,y:2}}
    },
    Vector3:class {}, Matrix4:class {multiplyMatrices(){return this}}
}
assert.throws(()=>run(),/未渲染/)
Plugins.all.push({id:'geckolib',installed:true})
assert.throws(()=>run({clip:'missing'}),/核对模型/)
assert.throws(()=>run({views:{'../wrong':[1,0,0]}}),/views.*名称以英文字母开头/)
assert.throws(()=>run({views:{top:[0,1,0]}}),/x 和 z 至少一个非零/)
assert.throws(()=>run({size:127}),/size.*128–2048.*像素/)
assert.throws(()=>run({fps:241}),/fps.*1–240.*帧\/秒/)
assert.throws(()=>run({hits:[NaN]}),/事件时间.*\[0, 1\].*秒/)
assert.throws(()=>run({dense:true}),/加密采样/)
assert.throws(()=>run({surfaces:[0]}),/面索引/)
const motion={keys:[0.4],curves:{},frames:[0,1],loop:false}
fs.writeFileSync('scan.json',JSON.stringify({model:'geometry.kite',parts:{'wing#1':{}},clips:{turn:motion}}))
assert.throws(()=>run({scan:'scan.json'}),/关键帧不匹配/)
assert.ok(!fs.existsSync('frames'))
assert.throws(()=>run({fps:2,focus:[0.2],hits:[0.5,0.7]}),/interrupt/)
assert.deepEqual(poses,[0,0.2,0.5,0.7,1,0,0.6])
assert.equal(Animation.selected,start)
assert.equal(Canvas.scene.background,'original')
assert.ok(disposed && lost && Timeline.playing && !fs.existsSync('frames/manifest.json'))
assert.throws(()=>run(),/EEXIST/)
"""
    subprocess.run(['node', '-e', probe, script], cwd=tmp_path, check=True)
