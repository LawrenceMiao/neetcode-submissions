class Node:
        def __init__(self, value, idx, next=None, prev=None):
            self.next: Node = next
            self.prev: Node = prev
            self.value: int = value
            self.idx: int = idx

class LRUCache:
    def __init__(self, capacity: int):
        # int -> node
        self.hashmap: dict = {}
        self.head: Node = None
        self.tail: Node = None
        self.capacity = capacity

        # next points to head
        # prev points to tail
        # tail -> O -> O -> head


    def get(self, key: int) -> int:
        # get the value
        if key in self.hashmap:
            # if found, move node to head
            get_node: Node = self.hashmap[key]
            if len(self.hashmap) == 1:
                pass
            elif get_node == self.tail:
                tail_adjacent = get_node.next

                get_node.next = None
                get_node.prev = self.head

                # do tail_adjacent  -> new tail
                tail_adjacent.prev = None
                self.tail = tail_adjacent

                # do head -> not head
                self.head.next = get_node
                self.head = get_node
            elif get_node == self.head:
                pass
            else:
                get_node_prev = get_node.prev
                get_node_next = get_node.next

                # move get_node to head
                get_node.next = None
                get_node.prev = self.head

                # do old head
                self.head.next = get_node

                # join links
                get_node_prev.next = get_node_next
                get_node_next.prev = get_node_prev

                # set new head
                self.head = get_node

            # return value
            return get_node.value
        else:
            return -1
        
    def put(self, key: int, value: int) -> None:
        if self.get(key) != -1:
            # update value
            self.hashmap[key].value = value
        else:
            # add it
            # do linkedlist stuff
            new_node = Node(value, key)
            if len(self.hashmap) == 0:
                self.head = new_node
                self.tail = new_node
            else:
                # put new_node at the head
                new_node.prev = self.head
                self.head.next = new_node

                # set new head
                self.head = new_node

            # add node to hashmap
            self.hashmap[key] = new_node

            if len(self.hashmap) > self.capacity:
                # remove tail
                self.tail.next.prev = None
                self.hashmap.pop(self.tail.idx)
                self.tail = self.tail.next
        
