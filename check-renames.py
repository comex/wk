import subprocess, sys, json
oldver, = sys.argv[1:]
def make_by_id(is_old):
    ret = {}
    for filename in ['radical.json', 'kanji.json', 'vocabulary.json', 'kana_vocabulary.json']:
        if is_old:
            json_text = subprocess.check_output(f'git show {oldver}:{filename} | ./.git/crypt/transcrypt smudge context=default', shell=True, text=True)
        else:
            json_text = open(filename).read()
        data = json.loads(json_text)
        for item in data:
            assert item['id'] not in ret
            ret[item['id']] = item
    return ret
old_by_id = make_by_id(True)
new_by_id = make_by_id(False)

for id in sorted({*old_by_id, *new_by_id}):
    old_item = old_by_id.get(id)
    new_item = new_by_id.get(id)
    kind = (old_item or new_item)['object']
    old_slug = old_item['data']['slug'] if old_item else '!'
    new_slug = new_item['data']['slug'] if new_item else '!'
    if old_slug != new_slug:
        print(f'{id}: {kind} "{old_slug}" => "{new_slug}"')
