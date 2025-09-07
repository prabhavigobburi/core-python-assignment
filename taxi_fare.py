def fare_for_trip(distance):
    return 50 + 10 * distance

trips = [5, 10, 3]
total = 0
for i, d in enumerate(trips, 1):
    fare = fare_for_trip(d)
    total += fare
    print(f"Trip {i}: ${fare}")
print("Total Fare:", "$" + str(total))
