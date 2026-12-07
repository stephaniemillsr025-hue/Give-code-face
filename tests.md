## Testing Rounds (6)

# Normal Booking 
Input - Ama, 25, The Last Lantern, 2, 2.
Output - Price per ticket = 30Ghc, Original Total = 60ghc, Group dis. = NO.

# A Customer aged 60 or above (6 or more people)
Input - John, 65, Echoes Of Avalon, 6, 6.
Output - Price per ticket = 40Ghc, Original Total = 240Ghc, Group dis. = -24Ghc, Final Amount = 216Ghc.

# A Teenager 
Input - Sarah, 15, Paper Kingdoms, 3, 3.
Output - Price per ticket = 20Ghc, Original total = 60Ghc, Group dis. = NO.

# Empty Name Slot
Input - NO NAME, 25, Neon Harbour, 2, 2.
Output - You forgot your name!

# Empty Movie Slot
Input - David, 35, NO MOVIE, 2,2.
Output - Cannot leave movie slot empty!

# Mismatched Ticket Number against People Watching
Input - David, 35, ,2,3.
Output - Not accurate (The number of tickets doesn't match the number of people.)


