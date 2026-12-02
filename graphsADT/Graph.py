

class Graph:
    def __init__(self,vertices):
        #this is a list of lists
        # self.numEdges = int(edges)
        self.neighbors= []
        for i in vertices:
            appendingList = []
            appendingList.append(i)
            self.neighbors.append(appendingList)


    def AddEdge(self,edge, vertex):
        if (self.IsEdge(edge, vertex)):
            return
        self.neighbors[vertex].append(edge)
        
    #checks if we have already added this edge
    def IsEdge(self,edge, vertex):
        if (edge in self.neighbors[vertex]):
            return True
        return False

    def GetNeighbors(self,vertex):
        if (vertex > len(self.neighbors) or vertex < 0):
            return
        #no neighbors
        if (len(self.neighbors[vertex[:]]) == 1):
            return
        return self.neighbors[vertex[1:]]

    #breadth first search algorithms!!
    def FindShortestPath(self, start, end):
        queue = []

