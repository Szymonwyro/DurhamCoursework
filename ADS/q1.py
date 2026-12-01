def compute_winner(history_A, history_B):
    """Computes the winner of the coin flipping game given the histories
    of players A and B.
    Returns "A" if player A wins, "B" if player B wins, and "D" if it is a draw.
    """
    if history_A.find("HTTH") == -1 and history_B.find("HTTH") == -1:
        return "D"
    if history_A.find("HTTH") == -1 and history_B.find("HTTH") != -1:
        return "B"
    if history_A.find("HTTH") != -1 and history_B.find("HTTH") == -1:
        return "A"
    
    def win_position(history):
        for i in range(len(history) - 3):
            if history[i:i+4] == "HTTH":
                return i

    positionA = win_position(history_A)
    positionB = win_position(history_B)

    if positionA < positionB:
        return "A"
    if positionA > positionB:
        return "B"
    if positionA == positionB:
        return "D"

def encode(history):
    """Takes as input a string representing the history of a player and returns its
    compressed representation."""

    compressed_history = ""
    count = 1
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
    if compressed_history == "":
        return ""
    piece = compressed_history[0] * int(compressed_history[1])
    return piece + decode(compressed_history[2:])

    # issue with doing large amount of recursions

def compute_winner_compressed(compressed_history_A, compressed_history_B):
    """Computes the winner of a game given two compressed histories. Your implementation
    must not use your implementations of compute_winner, the encoder/decoder pair, or some other
    technique that is identical to decoding the compressed move sequences before computing
    the winner as before."""
    def findWin(compressed_history):
        total = 0
        for i in range(0, len(compressed_history), 2):
            letter = compressed_history[i]
            count = int(compressed_history[i+1])
            if letter == "T" and count == 2 and i != 0 and i+1 < len(compressed_history):
                return total - 1
            total += count
        return total    # run not found, returns length of uncompressed histor

    A = findWin(compressed_history_A)
    B = findWin(compressed_history_B)

    if A < B:
        return "A"
    if A > B:
        return "B"
    if A == B:
        return "D"
            

    # this answer or one of the others must implement recursion

    raise NotImplementedError("Implement this function")