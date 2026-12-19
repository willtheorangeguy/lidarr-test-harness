from client import *
import sys, subprocess, xml.etree.ElementTree as ET
from urllib.error import URLError

def ready():
    try:
        token = ET.parse('/config/config.xml').findtext('ApiKey')
        if not token:
            return
        key.write_text(token)
        return api('system/status')
    except (OSError,ET.ParseError,URLError):
        return

def bootstrap():
    status = wait(ready)
    print(json.dumps({'version':status['version'],'name':status['appName'],'arch':os.uname().machine}))
    assert status['version'].startswith(VERSION), status['version']
    try:
        api('system/status',token='bad')
    except HTTPError as exc:
        assert exc.code in (401,403)
    else:
        raise AssertionError('invalid key accepted')
    for folder in ('library','staging'):
        path = Path('/data')/folder
        path.mkdir(exist_ok=True)
        os.chown(path,1000,1000)
    metadata=api('metadataprofile')[0]['id']
    (exchange/'metadata').write_text(str(metadata))
    if not any(r['path']=='/data/library' for r in api('rootfolder')):
        api('rootfolder',dict(path='/data/library',name='Library',defaultQualityProfileId=api('qualityprofile')[0]['id'],defaultMetadataProfileId=metadata))

def media(path):
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():
        subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','testsrc2=size=1280x720:rate=24','-f','lavfi','-i','sine=frequency=440','-c:a','aac','-t','8','-c:v','libx264','-preset','ultrafast',str(path)],check=True)
    assert float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))>=7

def command(name, **params):
    job = api('command',dict(name=name,**params))
    def done():
        state = api('command/'+str(job['id']))['status']
        assert state not in ('failed','aborted'),state
        return state=='completed'
    wait(done)

def seed():
    artist,=api('artist')
    album,=api('album?artistId='+str(artist['id']))
    track,=api('track?albumId='+str(album['id']))
    assert artist['artistName']=='Quartz Meadow' and album['title']=='Amber Valley'
    assert track['title']=='Morning' and track['hasFile']
    return dict(album=album['id'],artist=artist['id'],track=track['id'])

def effect(d):
    releases=api('release?albumId='+str(d['album']))
    assert not (exchange/'unexpected').exists()
    return (exchange/'search').exists() and any(r['indexer']=='Quartz' and r['title']=='Quartz Meadow - Amber Valley (2024) FLAC' for r in releases)
action=sys.argv[1]
if action=='ready':
    bootstrap()
    (exchange/'profile').write_text(str(api('qualityprofile')[0]['id']))
elif action=='seed':
    data = seed()
    manifest.write_text(json.dumps(data))
else:
    data=json.loads(manifest.read_text())
    assert effect(data)==(action=='assert'), 'unexpected extension effect'
