"""Run with openpyxl and LibreOffice (SOFFICE or soffice on PATH)."""
import os, subprocess, tempfile
from pathlib import Path
from openpyxl import load_workbook
from datetime import time

cases = [
    (690,60,'available'), (630,60,'overlap'), (690,60,'room_blocked'),
    (690,0,'invalid_time'), (690,121,'too_long'), (480,30,'past_time'),
    (780,60,'available'), (690,-1,'invalid_time'), (690,1.5,'invalid_time'),
    (690,'<b>','invalid_time'), (690,None,'invalid_time'),
    (540,121,'past_time'), (1380,60,'available'), (1380,61,'invalid_time'),
    (720,120,'available'), (870,15,'overlap')
]
expected_rows = [('B1',time(10),time(11)), ('B2',time(14),time(15))]
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    out = root/'out'
    out.mkdir()
    source = Path(__file__).with_name('Campus.xlsx')
    for i,(start,duration,expected) in enumerate(cases,1):
        book = load_workbook(source)
        sheet = book['Check']
        sheet['B5'] = start/1440
        sheet['B6'].value = duration
        sheet['B7'] = 'yes' if i == 3 else 'no'
        path = root/f'case{i}.xlsx'
        book.save(path)
        subprocess.run([os.getenv('SOFFICE','soffice'),
                        '-env:UserInstallation='+(root/'profile').as_uri(),
                        '--headless','--convert-to','xlsx','--outdir',str(out),str(path)],
                       capture_output=True,check=True,timeout=40)
        source = out/path.name
        data = load_workbook(source,data_only=True)['Check']
        flag,code,msg = [data[f'B{r}'].value for r in (11,12,13)]
        print('T'+str(i) if i<=7 else 'Extra',start,duration,code,flag,msg,flush=True)
        assert code == expected and flag == (code=='available') and msg
        rows = list(data.values)[15:17]
        assert rows == expected_rows, rows
        if i==7:
            print('T8 unchanged', rows,flush=True)
