from datetime import datetime, timedelta

tanaan = datetime.now()

print(tanaan)
print(tanaan.timestamp())

print(tanaan.year)
print(tanaan.month)
print(tanaan.day)

joulu = datetime(2026, 12, 24, 12)

erotus = joulu - tanaan
print(type(erotus))
print(erotus)

erapaiva = datetime.now() + timedelta(days=14)
print(erapaiva)
