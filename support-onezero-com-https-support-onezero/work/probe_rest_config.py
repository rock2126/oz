u='https://documentation-external.onezero.com:4434/RestAPI/oneZeroConfig.js';b,final,h=authed_read(u);s=b.decode(errors='replace');print(s[:14000],flush=True)
Path('work/rest-config.js').write_bytes(b)
