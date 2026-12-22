from pathlib import Path

p = Path(".github/scripts/sync_upstream.py")
s = p.read_text()
old = '''STREAMING_DATA_REQUEST_DEV2703_CONFLICT_BLOBS = (
    "1d282b35968cdb321c249ecf8a7c743996309577",
    "f4367adc0140208c9f30cd27a733ee1a8356688c",
    "dedca70b7500d0ade0a951e314d2890ef8f16fa9",
)
'''
new = old + '''
# Stable 2.7.0 carries the same conflict hunk as dev.3.
STREAMING_DATA_REQUEST_STABLE270_CONFLICT_BLOBS = (
    "1d282b35968cdb321c249ecf8a7c743996309577",
    "f4367adc0140208c9f30cd27a733ee1a8356688c",
    "0def1adf587cb00c8f64a678b000ba80625be458",
)
'''
assert s.count(old) == 1
s = s.replace(old, new)
old2 = '''                       STREAMING_DATA_REQUEST_DEV2703_CONFLICT_BLOBS,
                       STREAMING_DATA_REQUEST_STABLE260_CONFLICT_BLOBS,'''
new2 = '''                       STREAMING_DATA_REQUEST_DEV2703_CONFLICT_BLOBS,
                       STREAMING_DATA_REQUEST_STABLE270_CONFLICT_BLOBS,
                       STREAMING_DATA_REQUEST_STABLE260_CONFLICT_BLOBS,'''
assert s.count(old2) == 1
s = s.replace(old2, new2)
old3 = '''            STREAMING_DATA_REQUEST_DEV2703_CONFLICT_BLOBS: merge_streaming_data_request_dev2703,
            STREAMING_DATA_REQUEST_STABLE260_CONFLICT_BLOBS: merge_streaming_data_request_dev2602,'''
new3 = '''            STREAMING_DATA_REQUEST_DEV2703_CONFLICT_BLOBS: merge_streaming_data_request_dev2703,
            STREAMING_DATA_REQUEST_STABLE270_CONFLICT_BLOBS: merge_streaming_data_request_dev2703,
            STREAMING_DATA_REQUEST_STABLE260_CONFLICT_BLOBS: merge_streaming_data_request_dev2602,'''
assert s.count(old3) == 1
s = s.replace(old3, new3)
p.write_text(s)

t = Path(".github/scripts/test_sync_upstream.py")
ts = t.read_text()
oldt = '''            (sync_upstream.STREAMING_DATA_REQUEST_PATH,
             sync_upstream.STREAMING_DATA_REQUEST_DEV2703_CONFLICT_BLOBS,
             sync_upstream.resolve_streaming_data_request_conflict),'''
newt = oldt + '''
            (sync_upstream.STREAMING_DATA_REQUEST_PATH,
             sync_upstream.STREAMING_DATA_REQUEST_STABLE270_CONFLICT_BLOBS,
             sync_upstream.resolve_streaming_data_request_conflict),'''
assert ts.count(oldt) == 1
ts = ts.replace(oldt, newt)
t.write_text(ts)
print("patched")
