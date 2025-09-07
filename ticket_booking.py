def available_seats(total_seats, booked_seats):
    return [s for s in range(1, total_seats+1) if s not in booked_seats]

def book_seat(booked_seats, seat):
    if seat in booked_seats:
        return False
    booked_seats.append(seat)
    return True

def cancel_seat(booked_seats, seat):
    if seat in booked_seats:
        booked_seats.remove(seat)
        return True
    return False

total_seats = 10
booked = [2, 5, 7]
book_seat(booked, 3)
cancel_seat(booked, 5)
print("Available seats:", available_seats(total_seats, booked))
