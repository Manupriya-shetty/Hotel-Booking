from app import app

print('Registered endpoints:')
for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
    print(f"{rule.endpoint:30} {rule.rule}")
