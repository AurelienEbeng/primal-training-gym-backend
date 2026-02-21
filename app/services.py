import holidays
from datetime import datetime

def is_holiday(check_date, country='CA'):
    country_holidays = holidays.country_holidays(country)
    if check_date in country_holidays:
        return True
    else:
        return False
            
def is_weekend(date_obj):
     # Monday is 0, Sunday is 6
    return date_obj.weekday() >= 5
        
def convert_str_to_time(time_string):
    try:
        format_string = "%I:%M %p"
        return datetime.strptime(time_string, format_string).time()
    except ValueError:
        return time_string

def validate_form_data(date,time,classType):
    is_it_a_holiday = is_holiday(date)
    is_it_a_weekend = is_weekend(date)
    is_valid = True
    error_message = ""
    eight_am = convert_str_to_time("08:00 AM")
    six_am = convert_str_to_time("06:00 AM")
    ten_am = convert_str_to_time("10:00 AM")
    if classType == "Strength":
        if (is_it_a_holiday or is_it_a_weekend) and (time != eight_am ):
            is_valid=False
            error_message="The time choosen for weekend or holiday strength classes was not 8AM"
        elif not is_it_a_holiday and not is_it_a_weekend and time != six_am:
            error_message = "The time choosen for weekday strength classes was not 6AM"
            is_valid=False
    elif classType == "Conditioning":
        if (is_it_a_holiday or is_it_a_weekend) and (time != ten_am):
            error_message = "The time choosen for weekend or holiday conditioning classes was not 10AM"
            is_valid=False
        elif not is_it_a_holiday and not is_it_a_weekend and time != eight_am:
                error_message = "The time choosen for weekday conditioning classes was not 8AM"
                is_valid=False
    elif classType == "Community Classes":
        if is_it_a_weekend:
            error_message = "We do not offer community classes during the weekend"
            is_valid=False
        else:
            if not is_it_a_holiday and not is_it_a_weekend and time != eight_am:
                error_message = "The time choosen for weekday community classes was not 8AM"
                is_valid=False
    else:
        error_message = "We do not offer selected classes"
        is_valid=False
    return is_valid, error_message

def update_mutable_data_with_correct_time_format(mutable_data):
    time_from_request = mutable_data['time']
    converted_time = convert_str_to_time(time_from_request)
    mutable_data['time'] = converted_time
    return mutable_data