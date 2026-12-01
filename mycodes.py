import jdatetime

def myToday():
    today = jdatetime.date.today()
    myDate = today.strftime('%Y/%m/%d')
    return myDate