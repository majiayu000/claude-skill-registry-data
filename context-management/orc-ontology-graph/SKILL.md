---
name: orc-ontology-graph
description: Give an ORC node graph context. A code node searches a graph with the ontology library, writes its own blackboard key, and an LLM node reads it. Use when a tree needs retrieval from a custom graph, graph search over any predicate, typed traversal combined with lexical or embedding search, or a testable and traceable retrieval step.
---

# Give a node graph context

ORC's ontology is a standalone library, `ai.obney/ontology`, whose main public namespace is `ai.obney.ontology.interface` (`ai.obney.ontology.embedder`, `.index-store`, `.reranker` and `.grain` hold its protocols, index store and prepared batches). Any tree can use it. Add a code node that searches a graph and writes its own blackboard key. A downstream LLM node reads that key. The retrieval step is explicit, appears in the trace as its own node, and tests without a model.

## Use this skill when

- A node needs facts from a graph: parts and assemblies, a product catalog, a memory, a domain model.
- The graph has custom predicates, such as `shop:partOf` or `shop:compatibleWith`, and the answer lies along them.
- You combine typed traversal with lexical or embedding search and want one ranked list.
- You need to assert on exactly what the model was shown.

For ORC's own learning ontology, read [learning consumers](references/learning-consumers.md) first. It is a different graph with a different purpose.

## Setup

ORC's `components/ontology-service` depends on the library, so any ORC brick or test that reaches ontology-service has it on the classpath. The requires a graph tree uses:

```clojure
(:require [ai.obney.ontology.interface :as ontology]
          [ai.obney.orc.orc-service.interface :as sheet]   ; sheet/sequence, sheet/code, sheet/llm, build-workflow!, execute
          [clojure.string :as str])
```

Build a graph with the library's write functions. Each returns its result, or an anomaly map with `:cognitect.anomalies/category`:

```clojure
(def graph-id (:ontology-id (ontology/create-ontology! ctx {:name "Workshop"})))

(ontology/register-predicate! ctx graph-id {:predicate "shop:partOf" :policy {}})
(ontology/register-predicate! ctx graph-id {:predicate "shop:compatibleWith" :policy {:symmetric? true}})

(ontology/create-concept! ctx graph-id {:uri "urn:shop:bandsaw" :label "Bandsaw" :description "A saw with a continuous band blade."})
(ontology/create-concept! ctx graph-id {:uri "urn:shop:riser" :label "Riser Block" :description "Raises a saw's cutting height."})
(ontology/create-relationship! ctx {:source-ontology-id graph-id :source-uri "urn:shop:riser"
                                    :target-ontology-id graph-id :target-uri "urn:shop:bandsaw"
                                    :predicate "shop:compatibleWith"})
```

Every predicate a relationship uses must be registered first, except the defaults (`skos:broader`, `skos:narrower`, `skos:related`, `owl:sameAs`, `rdfs:subClassOf`).

## The core pattern

```clojure
(sheet/sequence "answer-from-graph"
  (sheet/code "graph-context"
    :fn "my.app/graph-context-node"
    :reads [:question] :writes [:graph-context])
  (sheet/llm "answer"
    :instruction "Answer the question from the graph context."
    :reads [:question :graph-context] :writes [:answer]))
```

The code node's function receives the execution context itself. The node's reads are under `:inputs`. The rest is the host's context: `:event-store`, `:tenant-id`, and the ontology keys `:ontology/store-id`, `:ontology/index-store` and `:ontology/indexes`. The function passes that context to the library and returns a map of writes.

```clojure
(defn graph-context-node [{:keys [inputs] :as context}]
  (let [result (ontology/search context graph-id {:query-text (:question inputs)
                                                  :signals #{:lexical}
                                                  :limit 5})]
    (when (:cognitect.anomalies/category result)
      (throw (ex-info (:cognitect.anomalies/message result) result)))
    {:graph-context (render result)}))

(defn render
  "One line per hit. Search results are concept records, so each carries its label and description."
  [hits]
  (str/join "\n" (map #(str "- " (:label %) ": " (:description %)) hits)))
```

A lexical-only node needs no index: it is the simplest valid form. Keep `:limit` small; the best few hits are the seeds of any walk. Lexical matching is plain token overlap by default and counts every shared word, including words like "of" and "the". Pass `:lexical-method :bm25` to weight words by how rare they are in the graph, and keep fixture descriptions free of incidental shared words.

Throw on an anomaly. A node that returns an empty context after a failed search gives the model nothing and hides the cause. A node that throws fails, and the failure names the signal.

The worked example, with custom predicates, fused search and tests, is in [code-node search](references/code-node-search.md).

## Which function for which need

All functions are in `ai.obney.ontology.interface`. Each takes the context, then the graph id.

| Need | Function |
| --- | --- |
| Concepts one relationship away, optionally over chosen predicates | `neighbours` with `:concept`, `:properties`, `:direction` |
| Spread outward from seeds and rank what is reached | `expand` with `:seeds`, `:decay`, `:max-depth`, `:weights` |
| Everything above or below a concept in a hierarchy | `ancestors`, `descendants` |
| How two concepts connect | `paths` with `:from`, `:to`, `:max-depth` |
| The concepts near seeds and the relationships among them | `subgraph` with `:seeds`, `:properties`, `:max-depth`, `:max-concepts` |
| Rank concepts by text or meaning | `search` with `:signals` from `:lexical`, `:embedding`, `:late-interaction`, `:graph` |
| Limit a search to a class, a relationship or an attribute value | `search` with `:classes`, `:exclude-classes`, `:related`, `:attributes`; see [code-node search](references/code-node-search.md) |
| Search ORC's learned claims or descriptions | `search-claims` and `search-descriptions` in `ai.obney.orc.ontology.interface`; see [learning consumers](references/learning-consumers.md) |
| Combine ranked lists, including your own | `fuse`, a pure function |
| Read concepts for rendering | `get-concept-map`, `get-concept-by-uri`, `get-relationships` |
| The schema a model needs to traverse: classes and predicate rules | `get-ontology`; see [schema context](references/schema-context.md) |
| The whole graph, schema and instances, as Turtle | `export-turtle`; check `:triple-count` before a prompt |
| Meaning-based search | A vector index in `:ontology/indexes`; see [indexes and embedders](references/indexes-and-embedders.md) |

`:properties` names predicates and includes the predicates that refine them. A refinement such as `shop:fastenedTo` refining `shop:partOf` is followed when you name `shop:partOf`. The `:graph` signal of `search` follows every predicate from `:seed-uris`.

## Rules

- Pass the host's context through. Never build a second one in the node.
- Check every library result for `:cognitect.anomalies/category`.
- Name the signals you want in `:signals`. A named signal that cannot be served fails the search and names the signal.
- Use `:on-signal-failure :partial` only when the node can use a partial answer, and write each signal's status into the context so the model and the trace see it.
- Render text for the model from concept fields. Keep the rendering deterministic.
- One graph per question domain. The graph id scopes every read.

## References

- [Code-node search](references/code-node-search.md): the pattern end to end, with the E4 code node, and the class, relationship and attribute filters of `search`.
- [Tree rerankers](references/tree-rerankers.md): turn any ORC tree into a reranker for a library search.
- [Schema context](references/schema-context.md): show a model the graph's classes and predicate rules, and when to give it the whole graph.
- [Indexes and embedders](references/indexes-and-embedders.md): vector and late-interaction indexes, the host context keys, catch-up, the companions, loud failure and partial search.
- [Learning consumers](references/learning-consumers.md): how ORC's own learning system uses the same library, how targets keep knowledge as claims, and how to search claims and descriptions.
- [Testing](references/testing.md): fake embedders, running a sheet with a fake provider, asserting on the prompt.
