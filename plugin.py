import os, subprocess, tempfile, zipfile
from pathlib import Path

def stage(run):
    with tempfile.TemporaryDirectory() as directory:
        work=Path(directory)
        package=work/'plugin'
        package.mkdir()
        if 'PLUGIN_BUILD' in os.environ:
            subprocess.run(['python',os.environ['PLUGIN_BUILD'],str(package)],check=True)
        elif 'PLUGIN_PATH' in os.environ:
            import shutil
            src=Path(os.environ['PLUGIN_PATH'])
            if src.suffix=='.zip':
                with zipfile.ZipFile(src) as z:
                    for f in z.namelist():
                        if f.endswith('.dll'):
                            (package/Path(f).name).write_bytes(z.read(f))
            else:
                shutil.copy(src,package)
        else:
            run('cp','app:/app/lidarr/bin/.',directory)
            sdk=next(line for line in subprocess.check_output(['dotnet','--list-sdks'],text=True).splitlines()
                     if line.startswith('8.0.428 '))
            compiler=Path(sdk.split('[',1)[1].rstrip(']'))/'8.0.428/Roslyn/bincore/csc.dll'
            subprocess.run(['dotnet',str(compiler),'-nostdlib','-target:library',
                '-out:plugin/Lidarr.Plugin.Quartz.dll',
                '-r:System.Private.CoreLib.dll,System.Runtime.dll,Lidarr.Core.dll,Lidarr.Common.dll,NLog.dll,FluentValidation.dll',
                str(Path('Quartz.cs').resolve())],cwd=work,check=True)
        assert list(package.glob('Lidarr.Plugin.*.dll')), 'No plugin assembly'
        run('exec','-T','runner','mkdir','-p','/plugin')
        run('cp',str(package)+'/.','runner:/plugin/')

