import sys,time,resource,json,os
def rss_mb(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024/1024,1) if sys.platform=='darwin' else round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,1)
# macOS ru_maxrss is bytes
