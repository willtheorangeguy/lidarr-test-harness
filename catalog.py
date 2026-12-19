from client import *
import sqlite3

db = sqlite3.connect('/config/'+APP+('3' if APP=='whisparr' else '')+'.db')
def add(table, **row):
    sql = f"INSERT INTO {table} ({','.join(row)}) VALUES ({','.join('?' for _ in row)})"
    return db.execute(sql,list(row.values())).lastrowid

profile = int((exchange/'profile').read_text())
title = 'Quartz Meadow'
folder = '/data/library/'+title
now = '2024-01-01 00:00:00'
metadata=int((exchange/'metadata').read_text())
import subprocess, shutil
target=Path('/config/plugins/local/quartz')
target.mkdir(parents=True,exist_ok=True)
for dll in Path('/plugin').glob('*.dll'):
    if dll.name.startswith('Lidarr.') and not dll.name.startswith('Lidarr.Plugin.'):
        raise ValueError('Remove bundled host assemblies')
    shutil.copy(dll,target)

def uid(n):
    return f'11111111-2222-4333-8444-{n:012d}'

path=Path(folder)/'Amber Valley'/'01 Morning.flac'
path.parent.mkdir(parents=True,exist_ok=True)
if not path.exists():
    subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','sine=duration=8',
                    '-metadata','artist='+title,'-metadata','album=Amber Valley','-metadata','title=Morning',
                    '-metadata','track=1','-metadata','MUSICBRAINZ_ARTISTID='+uid(1),
                    '-metadata','MUSICBRAINZ_ALBUMID='+uid(3),str(path)],check=True)
assert b'Morning' in subprocess.check_output(['ffprobe','-v','error','-show_format',str(path)])
if not db.execute('SELECT 1 FROM Artists').fetchone():
    a=add('ArtistMetadata',ForeignArtistId=uid(1),Name=title,Status=1,Images='[]',Links='[]',
          Genres='[]',Ratings='{}',Aliases='[]',OldForeignArtistIds='[]')
    add('Artists',CleanName='quartzmeadow',SortName=title,Path=folder,Monitored=1,QualityProfileId=profile,
        Tags='[]',Added=now,MetadataProfileId=metadata,ArtistMetadataId=a,MonitorNewItems=0)
    b=add('Albums',ArtistMetadataId=a,ForeignAlbumId=uid(2),Title='Amber Valley',Images='[]',
          CleanTitle='ambervalley',Monitored=1,AnyReleaseOk=1,OldForeignAlbumIds='[]',Added=now,
          AlbumType='Album',SecondaryTypes='[]',Links='[]',Genres='[]',Ratings='{}',ReleaseDate=now)
    e=add('AlbumReleases',AlbumId=b,ForeignReleaseId=uid(3),Title='Amber Valley',Status='Official',
          Duration=8000,TrackCount=1,Media='[{"number":1,"format":"CD","name":""}]',Monitored=1,OldForeignReleaseIds='[]')
    f=add('TrackFiles',AlbumId=b,Quality='{"quality":1}',Size=path.stat().st_size,
          DateAdded=now,Modified=now,Path=str(path))
    add('Tracks',ForeignTrackId=uid(4),Title='Morning',Explicit=0,Duration=8000,TrackFileId=f,
        MediumNumber=1,AbsoluteTrackNumber=1,TrackNumber='1',ForeignRecordingId=uid(5),
        AlbumReleaseId=e,ArtistMetadataId=a,OldForeignRecordingIds='[]',OldForeignTrackIds='[]')
db.commit()
