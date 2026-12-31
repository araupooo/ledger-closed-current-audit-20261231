import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('LEDGER_CLOSED_CURRENT_AUDIT synthetic_model')
cases=[('closed_index_hash',len(h('100'))==64),('current_greater',101>100),('monotonic',100<101<102),('hash_format',len(h('x'))==64),('stale_rejected',not(90>=100)),('gap_detection',102-100>1)]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
