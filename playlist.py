
def count(self):
    total = 0
    current = self.head

    while current is not None:
        total += 1
        current = current.next

    return total

def find(self, code):
    position = 0
    current = self.head

    while current is not None:
        if current.value == code:
            return position

        current = current.next
        position += 1

    return None
