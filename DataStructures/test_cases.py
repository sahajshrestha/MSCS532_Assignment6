from array_matrix import Array
from stack_queue import Stack, Queue
from linked_list import LinkedList

def test_array():
    print("=== Array Test ===")
    arr = Array()
    arr.insert(10)
    arr.insert(20)
    arr.insert(30)
    print("Array contents after insertion:", arr.data)
    print("Access index 1:", arr.access(1)) 
    arr.delete(0)
    print("Array after deleting index 0:", arr.data)
    print()

def test_stack():
    print("=== Stack Test ===")
    stack = Stack()
    stack.push(5)
    stack.push(9)
    stack.push(3)
    print("Stack contents (top last):", stack.stack)
    print("Popped:", stack.pop())  
    print("Popped:", stack.pop()) 
    print("Is empty:", stack.is_empty())  
    print("Popped:", stack.pop()) 
    print("Is empty:", stack.is_empty()) 
    print()

def test_queue():
    print("=== Queue Test ===")
    queue = Queue()
    queue.enqueue(3)
    queue.enqueue(7)
    queue.enqueue(1)
    print("Queue contents (front first):", queue.queue)
    print("Dequeued:", queue.dequeue()) 
    print("Dequeued:", queue.dequeue()) 
    print("Is empty:", queue.is_empty()) 
    print("Dequeued:", queue.dequeue()) 
    print("Is empty:", queue.is_empty()) 
    print()

def test_linked_list():
    print("=== Linked List Test ===")
    ll = LinkedList()
    ll.insert(10)
    ll.insert(20)
    ll.insert(30)
    print("Linked list contents (head first):")
    ll.traverse()
    ll.delete(20)
    print("After deleting value 20:")
    ll.traverse() 
    ll.delete(30)
    print("After deleting value 30:")
    ll.traverse() 
    ll.delete(10)
    print("After deleting value 10 (list should be empty):")
    ll.traverse()  
    print()

def main():
    test_array()
    test_stack()
    test_queue()
    test_linked_list()

if __name__ == "__main__":
    main()
