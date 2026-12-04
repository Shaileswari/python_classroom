# import sys
# lst=[1,2,23,55]
# print(sys.getsizeof(lst))

# import sys
# tup=(1,2,23,55)
# print(sys.getsizeof(tup))


from geopy.geocoders import Nominatim
geolocator=Nominatim(user_agent="geoapi")
location=geolocator.reverse("12.54,77.36")
print(location.address)


# first,*rest=(1,2,3,4)
# print(first)
# print(rest)