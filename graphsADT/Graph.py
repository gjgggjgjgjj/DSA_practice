

class Graph:
    def __init__(self,vertices):
        #this is a list of lists
        # self.numEdges = int(edges)
        self.neighbors= []
        for i in range(vertices):
            appendingList = []
            self.neighbors.append(appendingList)
        print("testing---- init neighbors")
        self.printVertices()
        print("\n-------\n")

    def printVertices(self):
        for i in range(len(self.neighbors)):
            print("position",i,":",self.GetNeighbors(i))

    def AddEdge(self, first, second):
        if (self.IsEdge(first, second) or first == None or second == None):
            return
        first = int(first)
        second = int(second)
        self.neighbors[first].append(second)
        
    #checks if we have already added this edge
    def IsEdge(self,first, second):
        if second in self.neighbors[first] or first == second:
            return True
        return False

    def GetNeighbors(self,vertex):
        if (vertex > len(self.neighbors) or vertex < 0):
            return
        #no neighbors
        # if (len(self.neighbors[vertex[:]]) == 1):
            # return
        return self.neighbors[vertex]

    #breadth first search algorithms!!
    def FindShortestPath(self, start, end):
        if start == end:
            return [start]

        queue = [start]
        checks = [-1] * len(self.neighbors)
        checks[start] = start

        while queue:
            current = queue.pop(0)

            #we found our goal
            if current == end:
                path = []
                node = end
                while node != start:
                    path.append(node)
                    node = checks[node]
                path.append(start)
                path.reverse()
                return path

            for neighbor in self.neighbors[current]:
                if checks[neighbor] == -1:
                    checks[neighbor] = current
                    queue.append(neighbor)

        return None



