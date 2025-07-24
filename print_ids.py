import json

with open('open_zoomstack_outdoor.json', 'r', encoding='utf-8') as f:
    style = json.load(f)

with open('layer_ids_ozs.txt', 'w', encoding='utf-8') as out:
    for layer in style.get('layers', []):
        if 'id' in layer:
            out.write(layer['id'] + '\n')
