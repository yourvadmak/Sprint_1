time = '1h 45m,360s,25m,30m 120s,2h 60s'
total_minutes = 0
for t in time.split(','):
    parts = t.split()
    for p in parts:
        if 'h' in p:
            total_minutes += int(p.replace('h', '')) * 60
        if 'm' in p:
            total_minutes += int(p.replace('m', ''))
        if 's' in p:
            total_minutes += int(p.replace('s', '')) // 60

print(total_minutes)