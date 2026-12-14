from _helpers import Fail, ensure, need, var


def check_my_name(m):
    v = need(m, "my_name")
    ensure(isinstance(v, str) and v.strip(), "`my_name` should be some text in quotes, like \"Sam\".")


def check_days_in_week(m):
    var(m, "days_in_week", 7)


def check_greeting(m):
    var(m, "greeting", "Hello, Python!")


def check_minutes_per_day(m):
    var(m, "minutes_per_day", 1440)


def check_sentence(m):
    var(m, "sentence", "I am learning Python in 2026")
