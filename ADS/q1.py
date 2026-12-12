def compute_winner(history_A, history_B):

    # .find() lets use check whether the sequence exists somewhere , returning -1 if not found
    # .find() does not give the position of the sequnece
    if history_A.find("HTTH") == -1 and history_B.find("HTTH") == -1:
        return "D"
    if history_A.find("HTTH") == -1 and history_B.find("HTTH") != -1:
        return "B"
    if history_A.find("HTTH") != -1 and history_B.find("HTTH") == -1:
        return "A"

    # a sliding window that slides across the history, we return the position of the first element of the winning sequence
    def win_position(history):
        for i in range(len(history) - 3):
            if history[i:i+4] == "HTTH":
                return i

    # variables that hold the win positions of each player
    # we could add 3 to the position to find the turn that they won on, but is irrelevant for finding the winner
    positionA = win_position(history_A)
    positionB = win_position(history_B)

    # comparisons and function returns
    if positionA < positionB:
        return "A"
    if positionA > positionB:
        return "B"
    if positionA == positionB:
        return "D"

def encode(history):

    # start with an empty compressed history that we will add to
    compressed_history = ""
    count = 1

    # walk through the list, first checking we have a result after the current one (not at end)
    # each time the next outcome is the same as the current, increment the count by one
    # if the next outcome is different to the current, we append the current and the count
    for i in range(len(history)):
        if i + 1 < len(history):
            if history[i] == history[i+1]:
                count += 1
            else:
                compressed_history += history[i]
                compressed_history += str(count)
                count = 1
        else:
            compressed_history += history[i]
            compressed_history += str(count)

    return compressed_history

def decode(compressed_history):

    # recursive appraoch for decode
    # we decode 2 elements at a time, the outcome and the count
    # our base case here is that we reach the end and have nothing to decode
    if compressed_history == "":
        return ""
    piece = compressed_history[0] * int(compressed_history[1])
    return piece + decode(compressed_history[2:])

    # issue with doing large amount of recursions

def compute_winner_compressed(compressed_history_A, compressed_history_B):

    # build function findWin that uses new logic on compressed_history_A/B
    # if we find a sequence TT (T2 compressed), as long as there is something before and after it
    # this must be a winning sequence because only a head could preceed it or follow it in the compressed version
    def findWin(compressed_history):
        total = 0
        for i in range(0, len(compressed_history), 2):
            letter = compressed_history[i]
            count = int(compressed_history[i+1])

            if letter == "T" and count == 2 and i != 0 and i+2< len(compressed_history):
                return total - 1
            
            total += count

        return total    # run not found, returns length of history

    A = findWin(compressed_history_A)
    B = findWin(compressed_history_B)

    if A < B:
        return "A"
    if A > B:
        return "B"
    if A == B:
        return "D"