"""Atomic generated-file writes, including brief retries for Windows sync locks."""
from pathlib import Path
import os,tempfile,time
def write_generated(path,text,encoding='utf-8'):
 path=Path(path)
 for attempt in range(6):
  temporary=None
  try:
   with tempfile.NamedTemporaryFile(mode='w',encoding=encoding,dir=path.parent,prefix='.unithink-',suffix='.tmp',delete=False) as handle:
    temporary=Path(handle.name);handle.write(text)
   os.replace(temporary,path)
   return
  except OSError as error:
   if temporary and temporary.exists():temporary.unlink(missing_ok=True)
   if error.errno not in (13,22) or attempt==5:raise
   time.sleep(.15*(attempt+1))
