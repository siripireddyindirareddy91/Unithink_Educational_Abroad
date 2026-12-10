/* Literal, Unicode-aware matching; never interprets search terms as HTML or regex. */
(function(root){
 const normalize=value=>String(value||'').normalize('NFKD').replace(/\p{M}/gu,'').toLocaleLowerCase().trim();
 const matches=(text,category,query,selected)=>(!selected||category===selected)&&normalize(query).split(/\s+/).filter(Boolean).every(word=>normalize(text).includes(word));
 const api=Object.freeze({matches});
 if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.UnithinkContentFilter=api;
})(typeof window!=='undefined'?window:globalThis);
