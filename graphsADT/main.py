from Graph import Graph

def fileToGraphClass(leFile):
    vertices = 0 #will update later
    edges = 0 # ..  ..

    with open(leFile, "r") as f:
        vertices = f.readline()
        edges = f.readline()

        #init graph
        retgraph = Graph(int(vertices))
        for line in f:
            #list of 
            parts = line.split()
            #if there isn't two parts
            if (len(parts) < 2):
                continue
            retgraph.AddEdge(int(parts[0]), int(parts[1]))
            print(parts)


    print("\n\n\n")
    retgraph.printVertices()
    return retgraph

def main():
    testGraph = fileToGraphClass("exampletestgraphfile.txt")
    myGraph = fileToGraphClass("GraphFile.txt")

    
    #test cases of using bfs to find random fastest travel time
    #chang which graph you want to test
    curGraph = testGraph
    print("\n\n\nHere are shortest path results")
    print("0 and 4",curGraph.FindShortestPath(0,4))
    print("2 and 3",curGraph.FindShortestPath(2,3))
    print("7 and 2",curGraph.FindShortestPath(7,2))
    print("2 and 4",curGraph.FindShortestPath(2,4))
    print("8 and 2",curGraph.FindShortestPath(8,2))
    print("6 and 1",curGraph.FindShortestPath(6,1))





if __name__=="__main__":
    main()
