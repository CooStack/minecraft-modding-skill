"""离线提取快照内的 OGG；浏览器只接收媒体字节，不加载上游页面。"""
from collections import defaultdict
import hashlib
import json
import zipfile

import numpy as np
from playwright.sync_api import sync_playwright

from resource_links import cache, snapshots

out = cache/'audio'
clips = out/'clips'
features = out/'features.jsonl'


def extract(rows):
    clips.mkdir(parents=True, exist_ok=True)
    sources = defaultdict(list)
    for row in rows:
        sha = row['sha']
        with zipfile.ZipFile(cache/(sha+'.zip')) as archive:
            for entry in archive.infolist():
                path = entry.filename.partition('/')[2]
                if not path.startswith(row['scope']) or not path.lower().endswith('.ogg'):
                    continue
                raw = archive.read(entry)
                key = hashlib.sha256(raw).hexdigest()
                if key not in sources:
                    dest = clips/(key+'.ogg')
                    if not dest.exists() or dest.read_bytes() != raw:
                        dest.write_bytes(raw)
                sources[key].append(dict(id=row['id'], sha=sha, path=path))
    return sources


decode = '''async files => Promise.all(files.map(async file => {
    try {
        const bytes = await file.arrayBuffer();
        const view = new DataView(bytes);
        const start = 27 + view.getUint8(26);
        const codec = new TextDecoder().decode(bytes.slice(start+1,start+7));
        const hz = codec === 'vorbis' ? view.getUint32(start+12,true) : 48000;
        const ctx = contexts[hz] ??= new OfflineAudioContext(1,1,hz);
        const audio = await ctx.decodeAudioData(bytes);
        const {length:n, sampleRate:rate, numberOfChannels:channels, duration} = audio;
        const wave = Array(64).fill(0);
        const data = Array.from({length:channels}, (_,c) => audio.getChannelData(c));
        let sum = 0;
        for (const x of data) {
            for (let k=0; k<64; k++) {
                let p = wave[k];
                const end = Math.floor(n*(k+1)/64);
                for (let i=Math.floor(n*k/64); i<end; i++) {
                    p = Math.max(p,Math.abs(x[i]));
                    sum += x[i]*x[i];
                }
                wave[k] = p;
            }
        }
        const peak = Math.max(...wave);
        function first(threshold) {
            let pos=n;
            for (const x of data) {
                for (let i=0; i<pos; i++) {
                    if (Math.abs(x[i]) >= threshold) {pos=i; break;}
                }
            }
            return pos;
        }
        const onset = first(peak*.05);
        const attack_ms = 1000*(first(peak*.9)-onset)/rate;
        const db = x => 20*Math.log10(Math.max(1e-8,x));
        const frames = Math.min(48,Math.ceil(n/512));
        const samples = new Float32Array(frames*channels*1024);
        for (let k=0; k<frames; k++) {
            const center = Math.floor((k+.5)*n/frames);
            const a = Math.max(0,center-512);
            data.forEach((x,c)=>samples.set(x.subarray(a,center+512),
                (k*channels+c)*1024+a-center+512));
        }
        const binary = new Uint8Array(samples.buffer);
        let str='';
        for (let i=0;i<binary.length;i+=32768)
            str += String.fromCharCode(...binary.subarray(i,i+32768));
        return {duration,rate,channels,peak_db:db(peak),rms_db:db(Math.sqrt(sum/n/channels)),
            attack_ms, wave:wave.map(p=>Math.min(1,+p.toFixed(6))), frames,
            pcm:btoa(str),error:''};
    } catch(e) {return {error:String(e)}}
}))'''


def spectrum(result):
    import base64
    pcm = np.frombuffer(base64.b64decode(result.pop('pcm')), '<f4').reshape(-1,1024)
    power = (abs(np.fft.rfft(pcm*np.hanning(1024)))**2).sum(axis=0)
    power[1:-1] *= 2
    hz = np.fft.rfftfreq(1024, 1/result['rate'])
    if power.sum():
        power /= power.sum()
    result.update(centroid_hz=float((hz*power).sum()), low=float(power[hz<250].sum()),
                  mid=float(power[(hz>=250)&(hz<4000)].sum()), high=float(power[hz>=4000].sum()))


def batches(keys):
    batch = []
    size = 0
    for key in keys:
        path = clips/(key+'.ogg')
        length = path.stat().st_size
        if batch and (len(batch)>=12 or size+length>512*1024):
            yield batch
            batch, size = [], 0
        batch.append(path)
        size += length
    if batch:
        yield batch


def main():
    rows = snapshots(False)
    sources = extract(rows)
    paths = sum(map(len,sources.values()))
    print(len(rows),paths,len(sources),flush=True)
    failed = silent = count = 0
    with sync_playwright() as pw, features.open('w',encoding='utf8') as output:
        browser = pw.chromium.launch(channel='msedge',headless=True)
        version = browser.version
        page = browser.new_page(offline=True)
        page.set_content('<input type=file multiple><script>const contexts={}</script>')
        field = page.locator('input')
        for batch in batches(sources):
            field.set_input_files(batch)
            results = field.evaluate('(el)=>('+decode+')(Array.from(el.files))')
            for path, result in zip(batch,results,strict=True):
                if result['error']:
                    failed += 1
                    result.update(dict.fromkeys('duration rate channels peak_db rms_db attack_ms centroid_hz low mid high wave'.split()))
                else:
                    spectrum(result)
                    silent += result['low']+result['mid']+result['high']==0
                obj = dict(hash=path.stem, sources=sources[path.stem], **result)
                print(json.dumps(obj,ensure_ascii=False,allow_nan=False,separators=(',',':')),file=output)
                count += 1
                if count%500==0:
                    print(count,failed,flush=True)
        browser.close()
    report = dict(snapshots=len(rows),paths=paths,unique=count,decoded=count-failed,failed=failed,
                  zero_spectrum=silent,decoder='Edge '+version+' Web Audio decodeAudioData',
                  methods=dict(hash='ZIP 范围内去首层路径，原始字节 SHA-256，非感知去重。',
                    rate='Vorbis 使用首包采样率，其他按 48000 Hz 解码；duration 为解码秒数。',
                    levels='全长全声道绝对峰值与均方根，dBFS 下限 -160，不限幅。',
                    attack_ms='任一声道绝对值首次达到全局峰值 5% 到首次达到 90% 的毫秒数；静音为零。',
                    wave='全长等分 64 段，各段跨声道绝对峰值，显示值截至 1。',
                    spectrum='全长均匀取 min(48,ceil(样本帧数/512)) 个中心，1024 点 Hann 窗，边缘补零；各窗各声道单边功率累加，含直流。功率加权质心 Hz；低 <250，中 [250,4000)，高 >=4000 Hz，零功率时全为零。'),
                  limitations='频谱抽样可能遗漏短瞬态；后续强峰会抬高起音测量阈值，可能拉长测得的起音时间，听感需试听确认。解码按批进行，单曲仍须能完整装入内存。')
    (out/'analysis.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
    print(count,failed,silent)


if __name__ == '__main__':
    main()
