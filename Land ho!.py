people_ahead = int(input())
boat_capacity = 20
round_trip = 20
one_way_trip = 10

if people_ahead < boat_capacity:
    print(one_way_trip)
else:
    trips_before_me = people_ahead // boat_capacity
    wait_time = trips_before_me * round_trip + 10
    print(wait_time)