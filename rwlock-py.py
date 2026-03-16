#!/usr/bin/env python3
"""Read-write lock implementation."""
import threading,time,argparse,random
class RWLock:
    def __init__(s): s.readers=0;s.lock=threading.Lock();s.write_lock=threading.Lock();s.read_lock=threading.Lock()
    def acquire_read(s):
        with s.read_lock:
            s.readers+=1
            if s.readers==1: s.write_lock.acquire()
    def release_read(s):
        with s.read_lock:
            s.readers-=1
            if s.readers==0: s.write_lock.release()
    def acquire_write(s): s.write_lock.acquire()
    def release_write(s): s.write_lock.release()
def main():
    p=argparse.ArgumentParser();p.add_argument("--demo",action="store_true")
    a=p.parse_args()
    if a.demo:
        rw=RWLock();data=[0]
        def reader(name):
            for _ in range(3):
                rw.acquire_read();print(f"  {name} reading: {data[0]}");time.sleep(random.uniform(0.05,0.1));rw.release_read()
        def writer(name):
            for _ in range(3):
                rw.acquire_write();data[0]+=1;print(f"  {name} wrote: {data[0]}");time.sleep(0.05);rw.release_write()
        threads=[threading.Thread(target=reader,args=(f"R{i}",)) for i in range(3)]+[threading.Thread(target=writer,args=(f"W{i}",)) for i in range(2)]
        for t in threads: t.start()
        for t in threads: t.join()
if __name__=="__main__": main()
