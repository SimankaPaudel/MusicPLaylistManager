import heapq

class PlayQueue:
    def __init__(self):
        self.queue = []

    def add(self, song):
        self.queue.append(song)

    def add_priority(self, song):
        # Push (-upvotes, title, song) so ties don’t compare Song objects
        heapq.heappush(self.queue, (-song.upvotes, song.title, song))

    def pop(self):
        if not self.queue:
            return None
        if isinstance(self.queue[0], tuple):
            return heapq.heappop(self.queue)[2]  # return the Song object
        else:
            return self.queue.pop(0)  # normal queue

    def show(self):
        print("--- Play Queue ---")
        for item in self.queue:
            if isinstance(item, tuple):
                print(item[2])  # print Song object
            else:
                print(item)


class ListeningHistory:
    def __init__(self):
        self.stack = []

    def push(self, song):
        self.stack.append(song)

    def pop(self):
        if self.stack:
            return self.stack.pop()
        return None

    def show(self):
        print("--- Listening History ---")
        for song in reversed(self.stack):
            print(song)
