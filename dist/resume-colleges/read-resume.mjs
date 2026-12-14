/* Browser-only extraction. Documents never leave the device. */
export const MAX_FILE_BYTES=5*1024*1024,MAX_TEXT=120000,MAX_XML=2*1024*1024;
export function validateFile(file){
  if(!file||file.size===0)throw Error('Choose a non-empty resume file.');
  if(file.size>MAX_FILE_BYTES)throw Error('Your resume must be 5 MB or smaller.');
  const ext=String(file.name).split('.').pop().toLowerCase();
  if(!['pdf','docx','txt'].includes(ext))throw Error('Use a PDF, DOCX or UTF-8 TXT file. Export older DOC files as DOCX or PDF.');
  return ext;
}
export function crc32(bytes){let crc=0xffffffff;for(const byte of bytes){crc^=byte;for(let i=0;i<8;i++)crc=(crc>>>1)^(0xedb88320&-(crc&1));}return (crc^0xffffffff)>>>0;}
export async function docxXML(buffer){
  const bytes=new Uint8Array(buffer),view=new DataView(buffer);
  const bad=()=>{throw Error('This DOCX is damaged or unsupported. Export a new DOCX or paste the resume text.');};
  if(bytes.length<22||view.getUint32(0,true)!==0x04034b50)bad();
  let end=-1;
  for(let i=bytes.length-22;i>=Math.max(0,bytes.length-65557);i--){if(view.getUint32(i,true)===0x06054b50&&i+22+view.getUint16(i+20,true)===bytes.length){end=i;break;}}
  if(end<0||view.getUint16(end+4,true)||view.getUint16(end+6,true))bad();
  const count=view.getUint16(end+10,true),size=view.getUint32(end+12,true),offset=view.getUint32(end+16,true);
  if(!count||count>2048||offset+size>end||offset===0xffffffff)bad();
  let pos=offset,entry=null;
  for(let i=0;i<count;i++){
    if(pos+46>offset+size||view.getUint32(pos,true)!==0x02014b50)bad();
    const nameLen=view.getUint16(pos+28,true),extra=view.getUint16(pos+30,true),comment=view.getUint16(pos+32,true);
    if(pos+46+nameLen+extra+comment>offset+size)bad();
    const name=new TextDecoder().decode(bytes.subarray(pos+46,pos+46+nameLen));
    if(name==='word/document.xml'){
      if(entry)bad();
      entry={flags:view.getUint16(pos+8,true),method:view.getUint16(pos+10,true),crc:view.getUint32(pos+16,true),compressed:view.getUint32(pos+20,true),length:view.getUint32(pos+24,true),local:view.getUint32(pos+42,true)};
    }
    pos+=46+nameLen+extra+comment;
  }
  if(!entry||entry.flags&1||![0,8].includes(entry.method)||entry.length>MAX_XML||entry.local+30>offset)bad();
  if(view.getUint32(entry.local,true)!==0x04034b50||view.getUint16(entry.local+8,true)!==entry.method)bad();
  const start=entry.local+30+view.getUint16(entry.local+26,true)+view.getUint16(entry.local+28,true);
  if(start+entry.compressed>offset)bad();
  let xml;
  if(entry.method===0)xml=bytes.slice(start,start+entry.compressed);
  else{
    if(typeof DecompressionStream==='undefined')throw Error('DOCX reading is unavailable in this browser. Use PDF or paste the text.');
    const reader=new Blob([bytes.slice(start,start+entry.compressed)]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader();
    const chunks=[];let total=0;
    try{for(;;){const {value,done}=await reader.read();if(done)break;total+=value.length;if(total>MAX_XML){await reader.cancel();bad();}chunks.push(value);}}finally{reader.releaseLock();}
    xml=new Uint8Array(total);let at=0;for(const chunk of chunks){xml.set(chunk,at);at+=chunk.length;}
  }
  if(xml.length!==entry.length||crc32(xml)!==entry.crc)bad();
  const text=new TextDecoder('utf-8',{fatal:true}).decode(xml);
  if(/<!DOCTYPE|<!ENTITY/i.test(text))bad();
  return text;
}
export async function readResume(file,{signal,onProgress=()=>{},preserveLines=false}={}){
  const ext=validateFile(file);signal?.throwIfAborted();
  const bytes=await file.arrayBuffer();signal?.throwIfAborted();
  let text='';
  if(ext==='txt'){
    try{text=new TextDecoder('utf-8',{fatal:true}).decode(bytes);}catch{throw Error('Save the text file as UTF-8, or paste your resume text.');}
    if(text.includes('\0')||/[\x01-\x08\x0e-\x1f]/.test(text))throw Error('This file is not readable plain text. Use PDF, DOCX or UTF-8 TXT.');
  }else if(ext==='docx'){
    const xml=await docxXML(bytes);signal?.throwIfAborted();
    const doc=new DOMParser().parseFromString(xml,'application/xml');
    if(doc.getElementsByTagName('parsererror').length)throw Error('The DOCX text could not be read. Export a new file or paste the text.');
    const ns='http://schemas.openxmlformats.org/wordprocessingml/2006/main';
    text=[...doc.getElementsByTagNameNS(ns,'p')].map(p=>[...p.getElementsByTagNameNS(ns,'t')].map(t=>t.textContent).join('')).join('\n');
  }else{
    if(!new TextDecoder().decode(new Uint8Array(bytes,0,Math.min(1024,bytes.byteLength))).includes('%PDF-'))throw Error('This is not a readable PDF file. Export a new PDF or paste the text.');
    const pdfjs=await import('./vendor/pdf.min.mjs');
    pdfjs.GlobalWorkerOptions.workerSrc='/resume-colleges/vendor/pdf.worker.min.mjs';
    const loading=pdfjs.getDocument({data:new Uint8Array(bytes),isEvalSupported:false,disableFontFace:true,useWasm:false,enableXfa:false,stopAtErrors:true,cMapUrl:'/resume-colleges/vendor/cmaps/',cMapPacked:true,standardFontDataUrl:'/resume-colleges/vendor/standard_fonts/'});
    const abort=()=>{loading.destroy().catch(()=>{});};signal?.addEventListener('abort',abort,{once:true});
    try{
      const pdf=await loading.promise;
      if(pdf.numPages>10)throw Error('Use a resume of 10 pages or fewer, or paste the relevant text.');
      const pages=[];
      for(let i=1;i<=pdf.numPages;i++){signal?.throwIfAborted();const page=await pdf.getPage(i);const content=await page.getTextContent();pages.push(preserveLines?content.items.map(item=>(item.str||'')+(item.hasEOL?'\n':' ')).join(''):content.items.map(item=>item.str||'').join(' '));onProgress(i,pdf.numPages);page.cleanup();if(pages.join('\n').length>MAX_TEXT)throw Error('The extracted resume is too long. Use a shorter file.');}
      text=pages.join('\n');
    }catch(error){if(error.name==='PasswordException')throw Error('Use an unlocked PDF, or paste the resume text.');if(error.name==='InvalidPDFException'||error.name==='UnknownErrorException')throw Error('The PDF could not be read. Try a new PDF, DOCX, or paste the text.');throw error;}
    finally{signal?.removeEventListener('abort',abort);await loading.destroy().catch(()=>{});}
  }
  signal?.throwIfAborted();
  if(text.length>MAX_TEXT)throw Error('The resume text is too long. Keep it under 120,000 characters.');
  if(text.trim().length<40||(text.match(/\p{L}/gu)||[]).length<20)throw Error('No useful text was found. Scanned PDFs need OCR first; you can paste your resume text instead.');
  return text.trim();
}
