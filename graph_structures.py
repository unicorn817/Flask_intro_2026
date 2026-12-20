class Vertex:
    def __init__(self, key):
        self.id = key
        self.connectedTo = {}

    def addNeighbor(self, neighbor, weight=0):
        self.connectedTo[neighbor] = weight

    def __str__(self):
        neighbors = [vertex.id for vertex in self.connectedTo]
        return f'{self.id} connectedTo: {neighbors}'

    def getConnections(self):
        return self.connectedTo.keys()

    def getId(self):
        return self.id

    def getWeight(self, neighbor):
        return self.connectedTo[neighbor]


class Graph:
    def __init__(self):
        self.vertList = {}
        self.numVertices = 0

    def addVertex(self, key):
        if key in self.vertList:
            return self.vertList[key]

        vertex = Vertex(key)
        self.vertList[key] = vertex
        self.numVertices += 1
        return vertex

    def getVertex(self, key):
        return self.vertList.get(key)

    def __contains__(self, key):
        return key in self.vertList

    def addEdge(self, source, destination, weight=0):
        source_vertex = self.addVertex(source)
        destination_vertex = self.addVertex(destination)
        source_vertex.addNeighbor(destination_vertex, weight)

    def getVertices(self):
        return self.vertList.keys()

    def __iter__(self):
        return iter(self.vertList.values())

    def to_adjacency_list(self):
        return {
            vertex.getId(): {
                neighbor.getId(): vertex.getWeight(neighbor)
                for neighbor in vertex.getConnections()
            }
            for vertex in self
        }

    def to_adjacency_matrix(self):
        vertices = list(self.getVertices())
        matrix = []
        for source in vertices:
            source_vertex = self.getVertex(source)
            matrix.append([
                source_vertex.getWeight(self.getVertex(destination))
                if self.getVertex(destination) in source_vertex.connectedTo
                else None
                for destination in vertices
            ])
        return vertices, matrix

    def generate_edges(self):
        return [
            (vertex.getId(), neighbor.getId(), vertex.getWeight(neighbor))
            for vertex in self
            for neighbor in vertex.getConnections()
        ]


def addEdge(graph, source, destination):
    graph.setdefault(source, [])
    graph.setdefault(destination, [])
    graph[source].append(destination)


def generate_edges(graph):
    return [
        (node, neighbor)
        for node, neighbors in graph.items()
        for neighbor in neighbors
    ]
