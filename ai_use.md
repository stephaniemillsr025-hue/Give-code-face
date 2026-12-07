# Platform and Prompts 
## Lovable 
- Chatgpt helped me develop this framework and prompts for lovable based on my entries on prefferred design and 
functionality.

Create a modern, professional Cinema Booking System website called "CINEBOOK".

DESIGN:
Use a modern, dark cinema-inspired theme.
Use a black and deep purple background.
Add subtle purple and blue gradients.
Use white text with purple accent colours.
Make the website visually attractive, clean and easy to navigate.
Use rounded cards, modern buttons and subtle animations.
Make it responsive for both desktop and mobile.

MAIN PAGE:
Create a welcoming homepage with:
The title "CINEBOOK".
A subtitle: "Your movie experience starts here."
A cinema-themed hero section.
A button labelled "Book Your Tickets".

BOOKING FORM:
Create a booking form with these fields:
Customer name (text input).
Customer age (number input).
Movie selection (dropdown or text input).
Number of people watching (number input).
Number of tickets being purchased (number input).

BOOKING LOGIC:
Implement the following rules:
If the customer name is empty, display "You forgot your name!"
If the movie field is empty, display "Cannot leave movie slot empty!"
Compare the number of people with the number of tickets:
If they are equal, display "Got it!"
Otherwise, display "Not accurate"

Calculate the ticket price based on age:
Age 60 or above = 40
Age 40 to 59 = 50
Age 20 to 39 = 30
Age 10 to 19 = 20
Below 10 = 10

Calculate the original total:
Total = Number of tickets × Ticket price.

Apply a 10% group discount if the number of people is 6 or more:
Discounted total = Original total × 0.9.
If fewer than 6 people are watching, keep the original total.

RESULTS SECTION:
After the user submits the form, display a booking summary showing:

Customer name.
Customer age.
Selected movie.
Number of people.
Number of tickets.
Price per ticket.
Original total.
Group discount (if applicable).
Final amount to pay.

Add a clear booking confirmation message.

IMPORTANT:
Make all form fields functional.
Make all calculations automatic.
Display helpful validation messages.
Do not use fake payment processing.
Do not require users to create accounts.
Keep the original pricing and calculation rules consistent with the specifications above.
Use clean, readable code and a professional user interface.
The final result should look like a real cinema ticket booking website, not a basic school form.
