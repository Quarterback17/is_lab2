from rdflib import Graph, URIRef, Literal, Namespace
from rdflib.namespace import RDF, RDFS

# Створення графа та простору імен
g = Graph()
NS = Namespace("http://example.org/animal#")

# Визначення відношень
is_a = RDF.type
part_of = URIRef(NS.part_of)
eats = URIRef(NS.eats)

# --- Створення класів та ієрархії (відношення is_a) ---
# Рівень 1
animal = NS.Animal
g.add((animal, RDFS.subClassOf, RDFS.Class))

# Рівень 2
mammal = NS.Mammal
bird = NS.Bird
fish = NS.Fish
insect = NS.Insect
g.add((mammal, RDFS.subClassOf, animal))
g.add((bird, RDFS.subClassOf, animal))
g.add((fish, RDFS.subClassOf, animal))
g.add((insect, RDFS.subClassOf, animal))

# Рівень 3
predator = NS.Predator
herbivore = NS.Herbivore
omnivore = NS.Omnivore
g.add((predator, RDFS.subClassOf, mammal))
g.add((herbivore, RDFS.subClassOf, mammal))
g.add((omnivore, RDFS.subClassOf, mammal))

# Рівень 4 (практичні класи)
dog = NS.Dog
cat = NS.Cat
lion = NS.Lion
cow = NS.Cow
eagle = NS.Eagle
shark = NS.Shark
g.add((dog, RDFS.subClassOf, predator))
g.add((cat, RDFS.subClassOf, predator))
g.add((lion, RDFS.subClassOf, predator))
g.add((cow, RDFS.subClassOf, herbivore))
g.add((eagle, RDFS.subClassOf, bird))  # Приклад ієрархії для птахів
g.add((shark, RDFS.subClassOf, fish))  # Приклад ієрархії для риб

# Класи для частин тіла та іншого
head = NS.Head
body = NS.Body
paw = NS.Paw
wing = NS.Wing
tail = NS.Tail
fur = NS.Fur
feather = NS.Feather

# --- Створення реалізацій (інстансів) ---
rex = NS.Rex
sirko = NS.Sirko
g.add((rex, is_a, dog))
g.add((sirko, is_a, dog))

murka = NS.Murka
g.add((murka, is_a, cat))

# --- Додавання зв'язків (відношення part_of та eats) ---
g.add((paw, part_of, dog))
g.add((tail, part_of, dog))
g.add((fur, part_of, tail))  # Шерсть є частиною хвоста
g.add((head, part_of, dog))

g.add((wing, part_of, eagle))
g.add((feather, part_of, wing))

g.add((lion, eats, cow))


# --- Функція для запитів ---
def find_path(graph, start_node, end_node, path=[]):
    """
    Рекурсивна функція для пошуку шляху між двома вузлами в графі.
    """
    path = path + [start_node]
    if start_node == end_node:
        return path
    if start_node not in [s for s, p, o in graph]:
        return None
    for s, p, o in graph.triples((start_node, None, None)):
        if o not in path:
            newpath = find_path(graph, o, end_node, path)
            if newpath: return newpath
    return None


def are_related(graph, term1_str, term2_str):
    """
    Перевіряє, чи пов'язані два терміни, шукаючи шлях між ними.
    """
    term1 = NS[term1_str]
    term2 = NS[term2_str]

    # Пошук шляху в прямому напрямку
    path1 = find_path(graph, term1, term2)
    if path1:
        print(f"Так, '{term1_str}' пов'язана з '{term2_str}'.")
        print(" -> ".join([node.split('#')[-1] for node in path1]))
        return

    # Пошук шляху у зворотному напрямку (якщо зв'язок непрямий)
    # Створюємо тимчасовий граф зі зворотними зв'язками
    reverse_graph = Graph()
    for s, p, o in graph:
        reverse_graph.add((o, p, s))

    path2 = find_path(reverse_graph, term1, term2)
    if path2:
        print(f"Так, '{term1_str}' пов'язана з '{term2_str}'.")
        # Виводимо шлях у логічному порядку
        print(" -> ".join([node.split('#')[-1] for node in reversed(path2)]))
        return

    print(f"Ні, прямий зв'язок між '{term1_str}' та '{term2_str}' не знайдено.")


# --- Приклад запиту ---
print("Перевірка зв'язку: Собака та Шерсть")
are_related(g, "Dog", "Fur")

print("\nПеревірка зв'язку: Орел та Пір'я")
are_related(g, "Eagle", "Feather")

print("\nПеревірка зв'язку: Лев та Корова")
are_related(g, "Lion", "Cow")

print("\nПеревірка зв'язку: Собака та Риба")
are_related(g, "Dog", "Fish")