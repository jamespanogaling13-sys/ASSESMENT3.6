#include <stdio.h>

#define SIZE 7

char nodes[SIZE] = {'P', 'A', 'N', 'O', 'G', 'L', 'I'};
int graph[SIZE][SIZE] = {0};
int visited[SIZE] = {0};

void addEdge(int u, int v) {
    graph[u][v] = 1;
    graph[v][u] = 1;
}

// Preorder: Print when first visiting
void preorder(int vertex) {
    visited[vertex] = 1;

    printf("%c ", nodes[vertex]);

    for (int i = 0; i < SIZE; i++) {
        if (graph[vertex][i] && !visited[i]) {
            preorder(i);
        }
    }
}

// Postorder: Print after visiting neighbors
void postorder(int vertex) {
    visited[vertex] = 1;

    for (int i = 0; i < SIZE; i++) {
        if (graph[vertex][i] && !visited[i]) {
            postorder(i);
        }
    }

    printf("%c ", nodes[vertex]);
}

int main() {
    // Graph connections
    addEdge(0, 1); // P - A
    addEdge(0, 2); // P - N
    addEdge(0, 4); // P - G
    addEdge(1, 4); // A - G
    addEdge(1, 3); // A - O
    addEdge(1, 5); // A - L
    addEdge(4, 2); // G - N
    addEdge(4, 6); // G - I
    addEdge(2, 5); // N - L
    addEdge(3, 6); // O - I

    printf("GRAPH - PANOGALING\n");

    printf("\nPreorder Traversal:\n");
    preorder(0);

    for (int i = 0; i < SIZE; i++)
        visited[i] = 0;

    printf("\n\nPostorder Traversal:\n");
    postorder(0);

    printf("\n");

    return 0;
}