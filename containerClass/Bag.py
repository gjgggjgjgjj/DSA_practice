

class first_Bag:
    def __init__(self):
        self.items = []

    #must override the equal sign for this to work

    def __iter__(self):
        for item in self.items:
            yield item

    def insert(self,item):
        if not self.exists(item):    #only when equal to 
            self.items.append(item)
            return True
        #so they are duplicate/ is detected
        return False

    #if the objects are the same it'll delete one
    def delete(self,item):
        for i in range(len(self.items)):
            if self.items[i] == item: 
                self.items.pop(i)
                return True
        return False

    def exists(self,item):
        for i in self.items:
            if i == item:
                return True
        return False

    #needs to be an entire object
    def retrieve(self,item):
        for record in self.items:
            if record == item:
                return record
        return None

    def getSize(self):
        return len(self.items)

#=========================================

#helper node
class Node:
    def __init__(self, item=None):
        self.item = item
        self.next = None
        self.prev = None


class linked_list_Bag:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.item
            current = current.next

    def exists(self, item):
        for record in self:
            if record == item:
                return True
        return False

    def insert(self, item):
        if self.exists(item):
            return False

        new_node = Node(item)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        self.size += 1
        return True

    def delete(self, item):
        current = self.head

        while current is not None:
            if current.item == item:
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev

                self.size -= 1
                return True

            current = current.next

        return False

    def retrieve(self, item):
        for record in self:
            if record == item:
                return record
        return None

    def getSize(self):
        return self.size

#===================================
#bst bag
class branch:
    def __init__(self, item=None):
        self.item = item
        self.l = None
        self.r = None


class bst_Bag:
    def __init__(self):
        self.head = None

    def __iter__(self):
        yield from self.iterR(self.head)

    def iterR(self, c):
        if c is not None:
            yield from self.iterR(c.l)
            yield c.item
            yield from self.iterR(c.r)

    def exists(self, item):
        return self.existsR(item, self.head)

    def existsR(self, item, c):
        if c is None:
            return False
        if item == c.item:
            return True
        elif item < c.item:
            return self.existsR(item, c.l)
        else:
            return self.existsR(item, c.r)

    def insert(self, item):
        if self.exists(item):
            return False
        self.head = self.insertR(item, self.head)
        return True

    def insertR(self, item, c):
        if c is None:
            c = branch(item)
        elif item < c.item:
            c.l = self.insertR(item, c.l)
        else:
            c.r = self.insertR(item, c.r)
        return c

    def retrieve(self, item):
        return self.retrieveR(item, self.head)

    def retrieveR(self, item, c):
        if c is None:
            return None
        if item == c.item:
            return c.item
        elif item < c.item:
            return self.retrieveR(item, c.l)
        else:
            return self.retrieveR(item, c.r)

    def delete(self, item):
        if not self.exists(item):
            return False
        self.head = self.deleteR(item, self.head)
        return True

    def deleteR(self, item, c):
        if c is None:
            return None
        if item < c.item:
            c.l = self.deleteR(item, c.l)
        elif item > c.item:
            c.r = self.deleteR(item, c.r)
        else:
            # Case 1 & 2: No child or one child
            if c.l is None:
                return c.r
            elif c.r is None:
                return c.l

            # Case 3: Two children -> replace with in-order successor (smallest in right subtree)
            successor = c.r
            while successor.l is not None:
                successor = successor.l
            c.item = successor.item
            c.r = self.deleteR(successor.item, c.r)
        return c

    def getSize(self):
        return self.getSizeR(self.head)

    def getSizeR(self, c):
        if c is None:
            return 0
        return 1 + self.getSizeR(c.l) + self.getSizeR(c.r) 
#---------------------------

class hash_Bag:
    def __init__(self):
        #this is the size of our list
        #using a prime number about double the size of our data
        self.size= 60013
        self.table = [None] * self.size
        self.items = 0  #will just add up and down accordingly
        self.deleted = "deleted"

    def __iter__(self):
        for item in self.table:
            if (item != None and item != self.deleted):
                yield item

    def insert(self, item):
        if (self.exists(item) == True):
            return False
        placeholder = hash(item) % self.size
        while (self.table[placeholder] != None and self.table[placeholder] != self.deleted):
            if (placeholder + 1 < self.size):
                placeholder += 1
            else:
                placeholder = 0
                # raise Exception("We exceeded the length of the self.size so fix it")
        self.table[placeholder] = item
        self.items += 1
        return True

    def delete(self, item):
        if (self.exists(item) == False):
            return False
        placeholder = hash(item) % self.size
        while (self.table[placeholder] != item):
            if (placeholder + 1 < self.size):
                placeholder += 1
            else:
                placeholder = 0
        #so once they are equal to each other table[placeholder] == item
        self.table[placeholder] = self.deleted
        self.items -= 1
        return True
        

    def exists(self, item):
        placeholder = hash(item) % self.size
        #init to false then check later
        exists = False
        while (self.table[placeholder] != None):
            #checking for if it exists lol
            if (self.table[placeholder] == item):
                exists = True
                return exists
            if (placeholder + 1 < self.size):
                placeholder += 1
            else:
                placeholder = 0
            #double check to see if after it is good
            #as i'm lazy to think enough to not just be redundant
            if (self.table[placeholder] == item):
                exists = True
                return exists
        return exists

    def retrieve(self, item):
        placeholder = hash(item) % self.size
        if (self.exists(item) == False):
            return
        while (self.table[placeholder] != None):
            if (self.table[placeholder] == item):
                return self.table[placeholder]
            if (placeholder + 1 < self.size):
                placeholder += 1
            else:
                placeholder = 0
            if (self.table[placeholder] == item):
                return self.table[placeholder]
        raise Exception("we shouldn't ever reach here!!! its retrieve!")



    def getSize(self):
        return self.items


