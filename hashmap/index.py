class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    def __repr__(self):
        result = ""
        curr = self
        while curr.next:
            result += f"{curr.value} -> "
            curr = curr.next
        result += f"{curr.value}"

        return result


class HashMap:
    def __init__(self):
        self.capacity = 4
        self.array = [None] * self.capacity

    def _get_index(self, key):
        return hash(key) % self.capacity

    def _load_factor(self):
        elements = 0

        for el in self.array:
            if isinstance(el, Node):
                while el:
                    elements += 1
                    el = el.next

        factor = elements / self.capacity
        return factor

    def _needs_resize(self):
        return self._load_factor() > 0.6

    def _resize(self):
        self.capacity *= 2
        new_array = [None] * self.capacity

        for el in self.array:
            if isinstance(el, Node):
                while el:
                    key = el.value[0]
                    index = self._get_index(key)
                    curr = new_array[index]
                    if curr is not None:
                        while curr.next:
                            curr = curr.next
                        curr.next = Node([key, el.value[1]])
                    el = el.next
        self.array = new_array

    def set(self, key, value):
        if self._needs_resize():
            self._resize()

        index = self._get_index(key)
        curr = self.array[index]
        if not isinstance(curr, Node):
            self.array[index] = Node([key, value])
        else:
            next_curr = None
            while curr:
                if curr.value[0] == key:
                    curr.value[1] = value
                    return
                if not curr.next:
                    next_curr = curr
                curr = curr.next
            next_curr.next = Node([key, value])

    def get(self, key):
        index = self._get_index(key)

        curr = self.array[index]
        if isinstance(curr, Node):
            while curr:
                if curr.value[0] == key:
                    return curr.value[1]
                curr = curr.next
        return None


hash_map = HashMap()

hash_map.set("apple", 2)
hash_map.set("ananas", 1)
hash_map.set("watermelon", 56)
hash_map.set("melon", 100)

print(hash_map.get("apple"))
print(hash_map.get("ananas"))
print(hash_map.get("watermelon"))
print(hash_map.get("melon"))
print(hash_map.array)
