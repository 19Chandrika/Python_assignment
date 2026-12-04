# 65. Create a MovieTicket class with a constructor accepting
class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number

    def display(self):
        print("Movie Name:", self.movie_name)
        print("Theatre:", self.theatre)
        print("Seat Number:", self.seat_number)
        print()

# Create three ticket objects
ticket1 = MovieTicket("Avengers", "PVR Cinemas", "A1")
ticket2 = MovieTicket("Leo", "INOX", "B5")
ticket3 = MovieTicket("Kantara", "Cinepolis", "C3")

# Display ticket details
ticket1.display()
ticket2.display()
ticket3.display()