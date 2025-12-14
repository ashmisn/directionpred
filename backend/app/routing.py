import osmnx as ox
import networkx as nx
from shapely.geometry import Point, Polygon
from typing import List, Tuple

# For simplicity, we will download graph for a bounding box region (e.g., a district)

ox.settings.use_cache = True
ox.settings.log_console = False


def download_graph_for_bbox(north, south, east, west, network_type='drive'):
    G = ox.graph_from_bbox(north, south, east, west, network_type=network_type)
    return G


def find_nearest_shelter_route(G: nx.Graph, origin_point: Tuple[float,float], shelters: List[Tuple[float,float]]) -> dict:
    orig_node = ox.nearest_nodes(G, origin_point[1], origin_point[0])
    # pick nearest shelter node
    shelter_nodes = [ox.nearest_nodes(G, lon, lat) for lat, lon in shelters]
    best = None
    for sn in shelter_nodes:
        try:
            length = nx.shortest_path_length(G, orig_node, sn, weight='length')
            path = nx.shortest_path(G, orig_node, sn, weight='length')
            if best is None or length < best['length']:
                best = {'shelter_node': sn, 'length': length, 'path': path}
        except Exception:
            continue
    if best is None:
        return {'error': 'no_path'}
    # convert path to lat/lon
    path_coords = [(G.nodes[n]['y'], G.nodes[n]['x']) for n in best['path']]
    return {
        'distance_m': best['length'],
        'path': path_coords
    }