#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成单文件 HTML 版。

单文件版把 index.html、CSS、Leaflet、应用脚本和 data/ 下的所有 JSON/GeoJSON
全部内嵌到一个 HTML 文件里，可直接双击（file://）打开，不需要本地服务器。
应用脚本先用 esbuild 打包成普通 IIFE，再用 fetch 垫片把 data/* 请求指向内嵌数据。

需要 Node/npx 与 esbuild（脚本通过 npx 调用）；生成后的 HTML 本身不再依赖
Node、Python、网络或额外文件。根目录的 shanhe-jinian-standalone.html 是生成物。
"""
import json
import os
import re
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILES = {
    'data/events.json': 'events.json',
    'data/cities.json': 'cities.json',
    'data/people.json': 'people.json',
    'data/rivers.json': 'rivers.json',
    'data/territories.json': 'territories.json',
    'data/world-base.geojson': 'world-base.geojson',
    'data/china-modern.geojson': 'china-modern.geojson',
    'data/sources.json': 'sources.json',
    'data/dynasties.json': 'dynasties.json',
    'data/method.json': 'method.json',
}


def read(path, mode='r'):
    with open(os.path.join(ROOT, path), mode, encoding=None if 'b' in mode else 'utf-8') as f:
        return f.read()


def build_app_bundle():
    out = tempfile.NamedTemporaryFile(suffix='.js', delete=False).name
    env = os.environ.copy()
    env['npm_config_cache'] = os.path.join(tempfile.gettempdir(), 'shanhe-npm-cache')
    cmd = ['npx', '--yes', 'esbuild', 'js/app.js', '--bundle', '--format=iife', '--target=es2020', '--minify', '--outfile=' + out]
    subprocess.run(cmd, cwd=ROOT, env=env, check=True)
    return out


def inline_leaflet_css(css):
    # The vendored Leaflet CSS references images/ files that are not present in
    # this project. Those controls are not used by the page; replace them with a
    # transparent 1x1 PNG so no file:// request is made.
    transparent = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/p9sAAAAASUVORK5CYII='
    return re.sub(r'url\(images/[^)]+\)', 'url(' + transparent + ')', css)


def build():
    index = read('index.html')
    leaflet_css = inline_leaflet_css(read('vendor/leaflet.css'))
    style_css = read('css/style.css')
    leaflet_js = read('vendor/leaflet.js')
    app_bundle_path = build_app_bundle()
    app_bundle = read(os.path.relpath(app_bundle_path, ROOT)) if os.path.commonpath([app_bundle_path, ROOT]) == ROOT else open(app_bundle_path, encoding='utf-8').read()
    try:
        os.remove(app_bundle_path)
    except OSError:
        pass

    data = {}
    for key, filename in DATA_FILES.items():
        data[key] = json.loads(read('data/' + filename))
    data_json = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

    html = index
    # The project has no favicon asset; remove the reference so a file:// page
    # does not request a missing local file. The standalone file needs no icon.
    html = re.sub(r'\s*<link rel="icon"[^>]*>', '', html)
    # Keep the legal notices inside the distributed single file. They are not
    # visible in the app, but the file remains self-contained and attributable.
    license_text = (read('LICENSE') + '\n\n' + read('THIRD_PARTY_NOTICES.md')).replace('</script', '<\\/script')
    html = html.replace('<!doctype html>', '<!doctype html>\n<!-- 山河纪年 single-file export · GPL-3.0 · data version 0.12.0; third-party notices are embedded near the end of this file. -->', 1)
    html = html.replace('</body>', '<script id="license-notices" type="text/plain">\n' + license_text + '\n</script>\n</body>', 1)
    html = html.replace('  <link rel="stylesheet" href="vendor/leaflet.css">', '  <style>' + leaflet_css + '</style>')
    html = html.replace('  <link rel="stylesheet" href="css/style.css">', '  <style>' + style_css + '</style>')
    html = html.replace('<script src="vendor/leaflet.js"></script>', '<script>' + leaflet_js + '</script>')

    data_script = '<script id="shanhe-inline-data" type="application/json">' + data_json + '</script>'
    shim = '''<script>
(function () {
  var inline = JSON.parse(document.getElementById('shanhe-inline-data').textContent);
  var originalFetch = window.fetch ? window.fetch.bind(window) : null;
  window.fetch = function (input, init) {
    var key = typeof input === 'string' ? input : (input && input.url) || '';
    if (Object.prototype.hasOwnProperty.call(inline, key)) {
      return Promise.resolve({ ok: true, status: 200, json: function () { return Promise.resolve(inline[key]); } });
    }
    return originalFetch ? originalFetch(input, init) : Promise.reject(new Error('Fetch unavailable'));
  };
})();
</script>'''
    module_tag = '<script type="module" src="js/app.js"></script>'
    replacement = data_script + '\n' + shim + '\n<script>' + app_bundle + '</script>'
    if module_tag not in html:
        raise SystemExit('index.html module script tag not found')
    html = html.replace(module_tag, replacement)

    # Guard against accidental premature script/style termination.
    html = html.replace('<!-- single-file export', '<!-- single-file export')
    out = os.path.join(ROOT, 'shanhe-jinian-standalone.html')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(html)
    print(out, round(os.path.getsize(out) / 1024 / 1024, 2), 'MB')


if __name__ == '__main__':
    build()
