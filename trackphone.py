
import phonenumbers
from phonenumbers import geocoder

phone_numbers1 = phonenumbers.parse("+254110081198")
phone_numbers2 = phonenumbers.parse("+254776008470")
phone_numbers3 = phonenumbers.parse("+254745586915")
phone_numbers4 = phonenumbers.parse("+254779510399")

print("\nPhone Numbers Location\n")
print(geocoder.description_for_number(phone_numbers1, "en"))
print(geocoder.description_for_number(phone_numbers2, "en"))
print(geocoder.description_for_number(phone_numbers3, "en"))
print(geocoder.description_for_number(phone_numbers4, "en"))