from flask import Flask, request, Response, render_template, redirect, jsonify
from flask_cors import CORS
import re
import colorsys
import json
import os
from api.style_template_outline import style_template_outline
from api.style_template_shaded import style_template_shaded
from api.style_template_dark import style_template_dark
from api.style_template_open_zoomstack_outdoor import style_template_open_zoomstack_outdoor

from api.style_template_ngd_monochrome import style_template_ngd_monochrome
from api.style_template_ngd_base import style_template_ngd_base

from urllib.parse import unquote

app = Flask(__name__)
CORS(app)

def parse_colour(colour_str):
    """Parse 'r,g,b' into a tuple of ints."""
    return tuple(map(int, colour_str.split(',')))

def rgb_to_str(rgb):
    """Convert (r, g, b) tuple to 'rgb(r,g,b)' string."""
    return f"rgb({rgb[0]},{rgb[1]},{rgb[2]})"

def rgb_to_hls(rgb):
    return colorsys.rgb_to_hls(*(c/255 for c in rgb))

def hls_to_rgb(hls):
    return tuple(int(round(c*255)) for c in colorsys.hls_to_rgb(*hls))

def adjust_brightness(rgb, target_brightness):
    h, l, s = rgb_to_hls(rgb)
    new_l = target_brightness / 255
    new_rgb = hls_to_rgb((h, new_l, s))
    return new_rgb

def find_min_brightness(style_template):
    matches = re.findall(
        r"rgb(a)?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([0-9.]+)\s*)?\)",
        style_template
    )
    min_brightness = 255
    for match in matches:
        r, g, b = map(int, match[1:4])
        brightness = sum((r, g, b)) / 3
        if brightness < min_brightness:
            min_brightness = brightness
    return min_brightness

def restyle_template(style_template, bg_colour, fg_colour, target_layer=None):
    bg_rgb = parse_colour(bg_colour)
    fg_rgb = parse_colour(fg_colour)

    def get_greyness(rgb):
        # Use perceived luminance for greyness (ITU-R BT.709)
        r, g, b = rgb
        return (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255

    def interpolate_rgb(fg, bg, t):
        return tuple(int(round(fg[i] + (bg[i] - fg[i]) * t)) for i in range(3))

    def replace_colour(match, fg_rgb, bg_rgb):
        is_rgba = match.group(1) == 'a'
        r, g, b = map(int, match.group(2, 3, 4))
        a = match.group(5) if is_rgba else None
        rgb_vals = (r, g, b)
        if rgb_vals == (255, 255, 255):
            new_rgb = bg_rgb
        elif rgb_vals == (0, 0, 0):
            new_rgb = fg_rgb
        else:
            greyness = get_greyness(rgb_vals)
            new_rgb = interpolate_rgb(fg_rgb, bg_rgb, greyness)
        if is_rgba:
            return f"rgba({new_rgb[0]},{new_rgb[1]},{new_rgb[2]},{a})"
        else:
            return rgb_to_str(new_rgb)

    def replace_hex_colour(match, fg_rgb, bg_rgb):
        rgb_vals = hex_to_rgb(match.group(0))
        if rgb_vals == (255, 255, 255):
            new_rgb = bg_rgb
        elif rgb_vals == (0, 0, 0):
            new_rgb = fg_rgb
        else:
            greyness = get_greyness(rgb_vals)
            new_rgb = interpolate_rgb(fg_rgb, bg_rgb, greyness)
        return rgb_to_hex(new_rgb)

    # If no target_layer, apply to all as before
    if not target_layer:
        # Replace hex colors first, then rgb/rgba
        result = re.sub(
            r'#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})',
            lambda m: replace_hex_colour(m, fg_rgb, bg_rgb),
            style_template
        )
        result = re.sub(
            r"rgb(a)?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([0-9.]+)\s*)?\)",
            lambda m: replace_colour(m, fg_rgb, bg_rgb),
            result
        )
        return result

    # Support multiple semicolon-separated target_layer terms
    try:
        style_json = json.loads(style_template)
    except Exception:
        # fallback: just return original if not valid JSON
        return style_template

    # Split target_layer by semicolon, strip whitespace, lowercase
    target_terms = [t.strip().lower() for t in target_layer.split(';') if t.strip()]
    for layer in style_json.get("layers", []):
        layer_id = str(layer.get("id", "")).lower()
        if any(term in layer_id for term in target_terms):
            # Replace all rgb/rgba and hex in paint/layout properties
            for prop in ("paint", "layout"):
                if prop in layer and isinstance(layer[prop], dict):
                    for k, v in layer[prop].items():
                        if isinstance(v, str):
                            # Replace hex colors
                            v2 = re.sub(
                                r'#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})',
                                lambda m: replace_hex_colour(m, fg_rgb, bg_rgb),
                                v
                            )
                            # Replace rgb/rgba
                            v2 = re.sub(
                                r"rgb(a)?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([0-9.]+)\s*)?\)",
                                lambda m: replace_colour(m, fg_rgb, bg_rgb),
                                v2
                            )
                            layer[prop][k] = v2
    return json.dumps(style_json, separators=(',', ':'))

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    if len(hex_color) == 3:
        hex_color = ''.join([c*2 for c in hex_color])
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return '#{:02X}{:02X}{:02X}'.format(*rgb)


def hsl_to_rgb_tuple(h, s, l):
    # h: 0-360, s/l: 0-100
    h = float(h) / 360.0
    s = float(s) / 100.0
    l = float(l) / 100.0
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return (int(round(r * 255)), int(round(g * 255)), int(round(b * 255)))

def rgb_to_hsl_tuple(r, g, b):
    r, g, b = [x / 255.0 for x in (r, g, b)]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    # colorsys uses HLS, but CSS uses HSL (swap l/s)
    return (int(round(h * 360)), int(round(s * 100)), int(round(l * 100)))

def hsl_to_gray(h, s, l):
    rgb = hsl_to_rgb_tuple(h, s, l)
    gray = rgb_to_gray(rgb)
    h_g, s_g, l_g = rgb_to_hsl_tuple(*gray)
    return (h_g, s_g, l_g)

def rgb_to_gray(rgb):
    # Use perceived luminance for grayscale (ITU-R BT.709)
    luminance = int(round(0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]))
    return (luminance, luminance, luminance)

def replace_colors_with_gray(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            obj[k] = replace_colors_with_gray(v)
        return obj
    elif isinstance(obj, list):
        return [replace_colors_with_gray(item) for item in obj]
    elif isinstance(obj, str):
        # Replace hex colors
        def hex_repl(m):
            rgb = hex_to_rgb(m.group(0))
            gray = rgb_to_gray(rgb)
            return rgb_to_hex(gray)
        s = re.sub(r'#([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})', hex_repl, obj)

        # Replace rgb() and rgba()
        def rgb_repl(m):
            r, g, b = map(int, m.group(2, 3, 4))
            a = m.group(5)
            gray = rgb_to_gray((r, g, b))
            if m.group(1) == 'a' and a is not None:
                return f'rgba({gray[0]},{gray[1]},{gray[2]},{a})'
            else:
                return f'rgb({gray[0]},{gray[1]},{gray[2]})'
        s = re.sub(
            r'rgb(a)?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([0-9.]+)\s*)?\)',
            rgb_repl,
            s
        )

        # Replace hsl() and hsla() with rgb()/rgba() grayscale
        def hsl_repl(m):
            h = m.group(2)
            s_ = m.group(3).replace('%', '')
            l_ = m.group(4).replace('%', '')
            a = m.group(5)
            rgb = hsl_to_rgb_tuple(h, s_, l_)
            gray = rgb_to_gray(rgb)
            if m.group(1) == 'a' and a is not None:
                return f'rgba({gray[0]},{gray[1]},{gray[2]},{a})'
            else:
                return f'rgb({gray[0]},{gray[1]},{gray[2]})'
        s = re.sub(
            r'hsl(a)?\(\s*(\d+)\s*,\s*(\d+)%\s*,\s*(\d+)%\s*(?:,\s*([0-9.]+)\s*)?\)',
            hsl_repl,
            s
        )
        return s
    else:
        return obj

def restyle_ngd_template_to_monochrome(style_template):
    try:
        style_json = json.loads(style_template)
    except Exception:
        return style_template
    style_json = replace_colors_with_gray(style_json)
    return json.dumps(style_json, separators=(',', ':'))

def apply_restyles(style_template, restyle_ops):
    """Apply a sequence of restyle operations to the style template."""
    result = style_template
    for op in restyle_ops:
        bg = op.get('background_colour', '255,255,255')
        fg = op.get('foreground_colour', '0,0,0')
        target = op.get('target_layer', None)
        result = restyle_template(result, bg, fg, target)
    return result

@app.route('/')
def root():
    return redirect('/demo')

@app.route('/outline_style')
def outline_style():
    restyle_param = request.args.get('restyle', None)
    hide_param = request.args.get('hide', None)
    
    if restyle_param or hide_param:
        try:
            style_json = json.loads(style_template_outline)
            # Apply hiding first
            if hide_param:
                hide_ops = json.loads(unquote(hide_param))
                for op in hide_ops:
                    target_layer = op['target_layer']
                    target_terms = [t.strip().lower() for t in target_layer.split(';') if t.strip()]
                    for layer in style_json.get("layers", []):
                        layer_id = str(layer.get("id", "")).lower()
                        if any(term in layer_id for term in target_terms):
                            if "layout" not in layer:
                                layer["layout"] = {}
                            layer["layout"]["visibility"] = "none"
            # Then apply styling
            if restyle_param:
                restyle_ops = json.loads(unquote(restyle_param))
                for op in restyle_ops:
                    bg = op.get('background_colour', '255,255,255')
                    fg = op.get('foreground_colour', '0,0,0')
                    target = op.get('target_layer', None)
                    style_json = json.loads(restyle_template(json.dumps(style_json), bg, fg, target))
            result = json.dumps(style_json)
        except Exception as e:
            return Response(f"Invalid parameter: {str(e)}", status=400)
    else:
        bg_colour = request.args.get('background_colour', '255,255,255')
        fg_colour = request.args.get('foreground_colour', '0,0,0')
        target_layer = request.args.get('target_layer', None)
        result = restyle_template(style_template_outline, bg_colour, fg_colour, target_layer)
    return Response(result, mimetype='text/plain')

@app.route('/open_zoomstack_outdoor_style')
def open_zoomstack_outdoor_style():
    restyle_param = request.args.get('restyle', None)
    hide_param = request.args.get('hide', None)
    
    if restyle_param or hide_param:
        try:
            style_json = json.loads(style_template_open_zoomstack_outdoor)
            # Apply hiding first
            if hide_param:
                hide_ops = json.loads(unquote(hide_param))
                for op in hide_ops:
                    target_layer = op['target_layer']
                    target_terms = [t.strip().lower() for t in target_layer.split(';') if t.strip()]
                    for layer in style_json.get("layers", []):
                        layer_id = str(layer.get("id", "")).lower()
                        if any(term in layer_id for term in target_terms):
                            if "layout" not in layer:
                                layer["layout"] = {}
                            layer["layout"]["visibility"] = "none"
            # Then apply styling
            if restyle_param:
                restyle_ops = json.loads(unquote(restyle_param))
                for op in restyle_ops:
                    bg = op.get('background_colour', '255,255,255')
                    fg = op.get('foreground_colour', '0,0,0')
                    target = op.get('target_layer', None)
                    style_json = json.loads(restyle_template(json.dumps(style_json), bg, fg, target))
            result = json.dumps(style_json)
        except Exception as e:
            return Response(f"Invalid parameter: {str(e)}", status=400)
    else:
        bg_colour = request.args.get('background_colour', '255,255,255')
        fg_colour = request.args.get('foreground_colour', '0,0,0')
        target_layer = request.args.get('target_layer', None)
        result = restyle_template(style_template_open_zoomstack_outdoor, bg_colour, fg_colour, target_layer)
    return Response(result, mimetype='text/plain')


@app.route('/shaded_style')
def shaded_style():
    restyle_param = request.args.get('restyle', None)
    hide_param = request.args.get('hide', None)
    
    if restyle_param or hide_param:
        try:
            style_json = json.loads(style_template_shaded)
            # Apply hiding first
            if hide_param:
                hide_ops = json.loads(unquote(hide_param))
                for op in hide_ops:
                    target_layer = op['target_layer']
                    target_terms = [t.strip().lower() for t in target_layer.split(';') if t.strip()]
                    for layer in style_json.get("layers", []):
                        layer_id = str(layer.get("id", "")).lower()
                        if any(term in layer_id for term in target_terms):
                            if "layout" not in layer:
                                layer["layout"] = {}
                            layer["layout"]["visibility"] = "none"
            # Then apply styling
            if restyle_param:
                restyle_ops = json.loads(unquote(restyle_param))
                for op in restyle_ops:
                    bg = op.get('background_colour', '255,255,255')
                    fg = op.get('foreground_colour', '0,0,0')
                    target = op.get('target_layer', None)
                    style_json = json.loads(restyle_template(json.dumps(style_json), bg, fg, target))
            result = json.dumps(style_json)
        except Exception as e:
            return Response(f"Invalid parameter: {str(e)}", status=400)
    else:
        bg_colour = request.args.get('background_colour', '255,255,255')
        fg_colour = request.args.get('foreground_colour', '0,0,0')
        target_layer = request.args.get('target_layer', None)
        result = restyle_template(style_template_shaded, bg_colour, fg_colour, target_layer)
    return Response(result, mimetype='text/plain')

@app.route('/dark_style')
def dark_style():
    restyle_param = request.args.get('restyle', None)
    hide_param = request.args.get('hide', None)
    
    if restyle_param or hide_param:
        try:
            style_json = json.loads(style_template_dark)
            # Apply hiding first
            if hide_param:
                hide_ops = json.loads(unquote(hide_param))
                for op in hide_ops:
                    target_layer = op['target_layer']
                    target_terms = [t.strip().lower() for t in target_layer.split(';') if t.strip()]
                    for layer in style_json.get("layers", []):
                        layer_id = str(layer.get("id", "")).lower()
                        if any(term in layer_id for term in target_terms):
                            if "layout" not in layer:
                                layer["layout"] = {}
                            layer["layout"]["visibility"] = "none"
            # Then apply styling
            if restyle_param:
                restyle_ops = json.loads(unquote(restyle_param))
                for op in restyle_ops:
                    bg = op.get('background_colour', '255,255,255')
                    fg = op.get('foreground_colour', '0,0,0')
                    target = op.get('target_layer', None)
                    style_json = json.loads(restyle_template(json.dumps(style_json), bg, fg, target))
            result = json.dumps(style_json)
        except Exception as e:
            return Response(f"Invalid parameter: {str(e)}", status=400)
    else:
        bg_colour = request.args.get('background_colour', '255,255,255')
        fg_colour = request.args.get('foreground_colour', '0,0,0')
        target_layer = request.args.get('target_layer', None)
        result = restyle_template(style_template_dark, bg_colour, fg_colour, target_layer)
    return Response(result, mimetype='text/plain')

@app.route('/ngd_monochrome_style')
def ngd_monochrome_style():
    restyle_param = request.args.get('restyle', None)
    hide_param = request.args.get('hide', None)
    
    if restyle_param or hide_param:
        try:
            style_json = json.loads(style_template_ngd_monochrome)
            # Apply hiding first
            if hide_param:
                hide_ops = json.loads(unquote(hide_param))
                for op in hide_ops:
                    target_layer = op['target_layer']
                    target_terms = [t.strip().lower() for t in target_layer.split(';') if t.strip()]
                    for layer in style_json.get("layers", []):
                        layer_id = str(layer.get("id", "")).lower()
                        if any(term in layer_id for term in target_terms):
                            if "layout" not in layer:
                                layer["layout"] = {}
                            layer["layout"]["visibility"] = "none"
            # Then apply styling
            if restyle_param:
                restyle_ops = json.loads(unquote(restyle_param))
                for op in restyle_ops:
                    bg = op.get('background_colour', '255,255,255')
                    fg = op.get('foreground_colour', '0,0,0')
                    target = op.get('target_layer', None)
                    style_json = json.loads(restyle_template(json.dumps(style_json), bg, fg, target))
            result = json.dumps(style_json)
        except Exception as e:
            return Response(f"Invalid parameter: {str(e)}", status=400)
    else:
        bg_colour = request.args.get('background_colour', '255,255,255')
        fg_colour = request.args.get('foreground_colour', '0,0,0')
        target_layer = request.args.get('target_layer', None)
        result = restyle_template(style_template_ngd_monochrome, bg_colour, fg_colour, target_layer)
    return Response(result, mimetype='text/plain')

@app.route('/ngd_base_style')
def ngd_base_style():
    restyle_param = request.args.get('restyle', None)
    hide_param = request.args.get('hide', None)
    
    if restyle_param or hide_param:
        try:
            style_json = json.loads(style_template_ngd_base)
            # Apply hiding first
            if hide_param:
                hide_ops = json.loads(unquote(hide_param))
                for op in hide_ops:
                    target_layer = op['target_layer']
                    target_terms = [t.strip().lower() for t in target_layer.split(';') if t.strip()]
                    for layer in style_json.get("layers", []):
                        layer_id = str(layer.get("id", "")).lower()
                        if any(term in layer_id for term in target_terms):
                            if "layout" not in layer:
                                layer["layout"] = {}
                            layer["layout"]["visibility"] = "none"
            # Then apply styling
            if restyle_param:
                restyle_ops = json.loads(unquote(restyle_param))
                for op in restyle_ops:
                    bg = op.get('background_colour', '255,255,255')
                    fg = op.get('foreground_colour', '0,0,0')
                    target = op.get('target_layer', None)
                    style_json = json.loads(restyle_template(json.dumps(style_json), bg, fg, target))
            result = json.dumps(style_json)
        except Exception as e:
            return Response(f"Invalid parameter: {str(e)}", status=400)
    else:
        bg_colour = request.args.get('background_colour', '255,255,255')
        fg_colour = request.args.get('foreground_colour', '0,0,0')
        target_layer = request.args.get('target_layer', None)
        result = restyle_template(style_template_ngd_base, bg_colour, fg_colour, target_layer)
    return Response(result, mimetype='text/plain')

@app.route('/demo')
def demo():
    return render_template('demo.html')

@app.route('/demo_ngd')
def demo_ngd():
    return render_template('demo_ngd.html')

@app.route('/layer_ids.txt')
def layer_ids():
    return render_template('layer_ids.txt')
@app.route('/layer_ids_ngd.txt')
def layer_ids_ngd():
    return render_template('layer_ids_ngd.txt')
@app.route('/layer_ids_ozs.txt')
def layer_ids_ozs():
    return render_template('layer_ids_ozs.txt')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)

# New route: /make_monochrome?style=filename.json
@app.route('/make_monochrome')
def make_monochrome():
    style_filename = request.args.get('style')
    if not style_filename:
        return jsonify({'error': 'Missing style parameter'}), 400
    # Only allow .json files in root folder
    if not style_filename.endswith('.json') or '/' in style_filename or '\\' in style_filename:
        return jsonify({'error': 'Invalid filename'}), 400
    style_path = os.path.join(app.root_path, '..', style_filename)
    if not os.path.isfile(style_path):
        return jsonify({'error': f'File {style_filename} not found'}), 404
    try:
        with open(style_path, 'r', encoding='utf-8') as f:
            style_data = f.read()
        mono_data = restyle_ngd_template_to_monochrome(style_data)
        mono_filename = f"mono_{style_filename}"
        mono_path = os.path.join(app.root_path, '..', mono_filename)
        with open(mono_path, 'w', encoding='utf-8') as f:
            f.write(mono_data)
        return jsonify({'success': True, 'output': mono_filename}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500