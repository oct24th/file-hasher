import hashlib
import zlib
from pathlib import Path

CHUNK_SIZE = 65536

def list_dir(path):
    p = Path(path)
    if not p.exists() or not p.is_dir():
        return None
    return sorted(p.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))

def compute_hashes(path, algorithms, progress_callback=None):
    results = {}
    hash_objs = {}
    
    if 'crc' in algorithms: results['crc_val'] = 0
    if 'md5' in algorithms: hash_objs['md5'] = hashlib.md5()
    if 'sha1' in algorithms: hash_objs['sha1'] = hashlib.sha1()
    if 'sha256' in algorithms: hash_objs['sha256'] = hashlib.sha256()

    with open(path, 'rb') as f:
        total_read = 0
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk: break
            total_read += len(chunk)
            
            if 'crc' in algorithms:
                results['crc_val'] = zlib.crc32(chunk, results['crc_val'])
            for name, obj in hash_objs.items():
                obj.update(chunk)
                
            if progress_callback: progress_callback(total_read)

    final_results = {}
    if 'crc' in algorithms:
        final_results['crc'] = format(results['crc_val'] & 0xFFFFFFFF, '08x')
    for name, obj in hash_objs.items():
        final_results[name] = obj.hexdigest()
        
    return final_results