from datetime import datetime

moscow_times = "Wednesday, October 2, 2002"
guardian = "Friday, 11.10.13"
daily_news = "Thursday, 18 August 1977"

moscow_times_dt = datetime.strptime(moscow_times, "%A, %B %d, %Y")
guardian_dt = datetime.strptime(guardian, "%A, %d.%m.%y")
daily_news_dt = datetime.strptime(daily_news, "%A, %d %B %Y")

print(repr(moscow_times_dt))
print(repr(guardian_dt))
print(repr(daily_news_dt))

