#include <iostream>
#include <vector>
#include <queue>

using namespace std;

// Dijkstra's Algorithm using Min Heap (Priority Queue)
// Time Complexity: O(E log V)

void dijkstra(int V, vector<vector<pair<int, int>>> &adj, int src) {

    priority_queue<pair<int, int>,
                   vector<pair<int, int>>,
                   greater<pair<int, int>>> pq;

    vector<int> dist(V, 1e9);

    dist[src] = 0;
    pq.push({0, src});

    while (!pq.empty()) {

        int node = pq.top().second;
        int dis = pq.top().first;
        pq.pop();

        for (auto it : adj[node]) {

            int adjNode = it.first;
            int edgeWeight = it.second;

            if (dis + edgeWeight < dist[adjNode]) {

                dist[adjNode] = dis + edgeWeight;
                pq.push({dist[adjNode], adjNode});
            }
        }
    }

    cout << "Shortest distances from source node " << src << ":\n";

    for (int i = 0; i < V; i++) {
        cout << "Node " << i << " -> " << dist[i] << endl;
    }
}

int main() {

    int V = 5;

    vector<vector<pair<int, int>>> adj(V);

    adj[0].push_back({1, 2});
    adj[0].push_back({2, 4});

    adj[1].push_back({2, 1});
    adj[1].push_back({3, 7});

    adj[2].push_back({4, 3});

    adj[3].push_back({4, 1});

    int source = 0;

    dijkstra(V, adj, source);

    return 0;
}