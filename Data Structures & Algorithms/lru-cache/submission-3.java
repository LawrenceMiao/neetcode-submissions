
class Node {
    public Node prev;
    public Node next;
    public int value;
    public int key;

    public Node(int key, int value) {
        this.key = key;
        this.value = value;
    }
}

class LRUCache {

    private Map<Integer, Node> hashmap;
    private int capacity;
    private Node tail;
    private Node head;

    public LRUCache(int capacity) {
        this.hashmap = new HashMap<>();
        this.capacity = capacity;
        this.tail = null;
        this.head = null;
    }
    
    public int get(int key) {
        // find the key
        Node get_node = this.hashmap.get(key);
        // does key exist?
        if (get_node != null) {
        
            // move node to head
            if (get_node == this.head) {
                // do nothing
            } else if (get_node == this.tail) {
                
                Node old_head = this.head;
                Node new_tail = this.tail.next;

                // move from tail to head
                get_node.next = null;
                get_node.prev = old_head;
                this.head = get_node;

                // new tail
                new_tail.prev = null;
                this.tail = new_tail;

                // old head
                old_head.next = get_node;
            } else {
                Node get_node_prev = get_node.prev;
                Node get_node_next = get_node.next;
                Node old_head = this.head;

                // move from middle to head
                get_node.prev = old_head;
                get_node.next = null;
                old_head.next = get_node;
                this.head = get_node;
                
                // also need to join links
                get_node_prev.next = get_node_next;
                get_node_next.prev = get_node_prev;
            }

            return get_node.value;

        } else {
            return -1;
        }
        
    }
    
    public void put(int key, int value) {
        // does key exist?
        if (this.get(key) != -1) {
            this.hashmap.get(key).value = value;
        } else {
            // no -> add to hashmap
            Node new_node = new Node(key, value);
            this.hashmap.put(key, new_node);

            // add to linkedlist head
            if (this.hashmap.size() == 1) {
                this.tail = new_node;
                this.head = new_node;
            } else {
                Node old_head = this.head;

                new_node.prev = old_head;
                new_node.next = null;
                this.head = new_node;

                old_head.next = new_node;
            }

        }
        
        if (this.hashmap.size() > this.capacity) {
            // remove the tail
            Node new_tail = this.tail.next;
            new_tail.prev = null;
            this.hashmap.remove(this.tail.key);
            this.tail = new_tail;
        }
    }
}
