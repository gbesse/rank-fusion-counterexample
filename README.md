# rank-fusion-counterexample

## Français

Expliquer les changements de classement provoqués par la fusion RRF.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m rank_fusion_counterexample examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Balaie constante et profondeur d’une fusion RRF classique, avec contribution de chaque rang. Le contre-exemple fourni change le premier résultat sans changer les listes sources, ce qui rend le réglage discutable et reproductible.

### Limites

Classements fournis, aucun moteur ni jugement de pertinence ; l’outil ne prouve pas qu’une configuration est meilleure. Égalités départagées par ID, méthode classique explicitement reconnue.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Explain ranking changes caused by RRF fusion.

Synthetic data; no network access or secret required.

```sh
python -m rank_fusion_counterexample examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Sweeps the constant and depth of classical RRF with every rank contribution. The supplied counterexample changes the top result without changing source rankings, making tuning inspectable and reproducible.

### Limits

Supplied rankings, no retrieval engine or relevance judgments; does not prove one configuration better. Ties break by ID and the classical method is explicitly acknowledged.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Explicar cambios de clasificación causados por fusión RRF.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m rank_fusion_counterexample examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Explora constante y profundidad de RRF clásico con cada contribución. El contraejemplo cambia primer resultado sin cambiar listas fuente, haciendo ajuste inspeccionable y reproducible.

### Límites

Listas suministradas, sin motor o juicios de relevancia; no demuestra mejor configuración. Empates por ID y método clásico reconocido.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion


## Mise à jour / Update / Actualización

La grille est bornée à 200 000 contributions avant allocation des résultats, y compris si plusieurs classements partagent les mêmes documents.

Bound fusion grid expansion before allocating results. Requests producing more than 200,000 contributions are rejected.

Limitar la expansión de la cuadrícula antes de asignar resultados. Se rechazan solicitudes con más de 200.000 contribuciones.
