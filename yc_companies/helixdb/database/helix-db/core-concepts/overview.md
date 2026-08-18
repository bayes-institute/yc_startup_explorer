# HelixDB Docs

**URL:** https://docs.helix-db.com/database/helix-db/core-concepts/overview
**Description:** Take the Get Started query apart operation by operation, then read its request and response

---

### On this page

The whole query
1. Pick the batch type
2. Create the two nodes
3. Connect them with a directed edge
4. Follow the new edge in the same transaction
5. Choose what comes back
6. Name the request
7. Run it
8. Read the response
9. Read it back in a later request
Next steps

## Build and run a query

### ​
The whole query

Rust
TypeScript
Go
Python
JSON
use helix_db::dsl::prelude::*;

#[query]
fn write_users() -> WriteBatch {
    write_batch()
        .var_as("alice", g().add_n("User", vec![("name", "Alice")]))
        .var_as("bob", g().add_n("User", vec![("name", "Bob")]))
        .var_as(
            "follow",
            g()
                .n(NodeRef::var("alice"))
                .add_e(
                    "FOLLOWS",
                    NodeRef::var("bob"),
                    vec![("since", "2026-07-24")],
                ),
        )
        .var_as(
            "friends",
            g()
                .n(NodeRef::var("alice"))
                .out(Some("FOLLOWS"))
                .value_map(Some(vec!["$id", "name"])),
        )
        .returning(["alice", "bob", "friends"])
}

See all 26 lines

Four named entries run in order, and later entries reuse earlier results by name:

### ​
1. Pick the batch type

Rust
TypeScript
Go
Python
JSON
write_batch()

A batch is a list of named entries plus the names to return. A write batch is the only batch that accepts a mutating traversal. Rust and TypeScript reject addN in a read batch at compile time, and Go and Python reject it while the request is being built, so a stray write in a read path never reaches the server.

All entries in one batch commit or roll back together, which is what lets entry 4 read the edge that entry 3 has only just created.

### ​
2. Create the two nodes

Rust
TypeScript
Go
Python
JSON
.var_as("alice", g().add_n("User", vec![("name", "Alice")]))

varAs adds one entry and gives it a name. g() starts an empty traversal, so addN here is a source operation with no input and creates exactly one node. Given an input stream instead, addN creates one node per incoming row.

Properties travel as ordered [name, value] pairs, and each value carries its type tag (string, i64, f64, bool, date_time, bytes, and the array and object variants). The { "value": … } wrapper distinguishes a literal from an { "expr": … } reference such as a parameter.

The name alice is local to this transaction. It is not a stored variable, a route, or a server-side binding, and it is gone once the response is sent.

### ​
3. Connect them with a directed edge

Rust
TypeScript
Go
Python
JSON
.var_as(
    "follow",
    g()
        .n(NodeRef::var("alice"))
        .add_e("FOLLOWS", NodeRef::var("bob"), vec![("since", "2026-07-24")]),
)

Unlike addN, addE needs an input stream: the nodes in that stream become the edge sources, and to is the target. n(NodeRef.var("alice")) turns entry 1’s result back into a stream, which is why add_e carries an input of { "nodes": { "reference": { "var": "alice" } } }.

Direction comes from the operation, not the label: Alice is the source and Bob is the target, so traversing out from Alice reaches Bob. If the input stream held several nodes, addE would create one edge per source node.

since is stored as a plain string here because the value is written as a string. Use a date-time property when you need range comparisons or ordering on it.

follow is not listed in returning, so it never appears in the response. The entry still runs. Leave write-only steps out of returning to keep the payload small.

### ​
4. Follow the new edge in the same transaction

Rust
TypeScript
Go
Python
JSON
.var_as(
    "friends",
    g()
        .n(NodeRef::var("alice"))
        .out(Some("FOLLOWS"))
        .value_map(Some(vec!["$id", "name"])),
)

This entry is a read inside a write batch. It starts at Alice again, walks out along FOLLOWS, and projects two fields from whatever it lands on. The edge from entry 3 is uncommitted at this point but still visible, because the batch is one transaction.

Each chained operation consumes the previous stream and wraps it as input, so the AST nests in the opposite order to the builder chain: the last operation you write is the outermost JSON object, and the source sits at the innermost position.

out returns the destination nodes of outgoing edges. Passing a label does more than filter the results — it narrows which edges are read in the first place, so always pass one when the schema provides it.

Operation	Result
out(label)	Destination nodes of outgoing edges
in(label)	Source nodes of incoming edges
both(label)	Adjacent nodes in either direction
outE(label) / inE(label)	The edges themselves

### ​
5. Choose what comes back

Rust
TypeScript
Go
Python
JSON
.returning(["alice", "bob", "friends"])

returning picks which named entries appear in the response body. Names it omits still execute; they are simply not serialized back to the client.

### ​
6. Name the request

Rust
TypeScript
Go
Python
JSON
let request = write_users();

Rust’s #[query] macro rewrites the function to return a request and sets query_name from the function name. TypeScript and Python convert a batch with toQueryRequest / to_query_request, and Go’s WriteQuery(name) took the name up front.

query_name is optional diagnostic metadata for gateway logs and query diagnostics. It does not create a stored endpoint or deploy anything; a missing or null name is reported as __dynamic__.

### ​
7. Run it

Rust
TypeScript
Go
Python
CLI
let client = helix_db::Client::new(None)?;
let response: serde_json::Value = client.query(request).send().await?;

### ​
8. Read the response

The response is a flat object keyed by the names in returning:

{
  "alice": [{ "$id": 0 }],
  "bob": [{ "$id": 1 }],
  "friends": [{ "$id": 1, "name": "Bob" }]
}

The shape of each value depends on how its entry ended:

Key	Entry ended with	Shape
alice, bob	add_n, a node stream	One object per node containing its $id
friends	value_map, a terminal projection	One object per row containing the selected properties

Node and edge IDs are unsigned 64-bit integers, and projected properties come back as plain JSON values rather than the tagged form used in the request.

Returning a raw stream is rarely what a caller wants. End an entry with the terminal that produces the shape you need — each of these replaces valueMap on the friends entry:

### ​
9. Read it back in a later request

Once the write has committed, the same traversal works from a read batch — Alice is now found by property instead of by a name from an earlier entry:

Rust
TypeScript
Go
Python
JSON
read_batch()
    .var_as(
        "alice",
        g()
            .n_with_label("User")
            .where_(Predicate::eq("name", "Alice"))
            .limit(1),
    )
    .var_as(
        "friends",
        g()
            .n(NodeRef::var("alice"))
            .out(Some("FOLLOWS"))
            .dedup()
            .value_map(Some(vec!["$id", "name"])),
    )
    .returning(["friends"]);

It returns the same rows the write batch already reported:

{ "friends": [{ "$id": 1, "name": "Bob" }] }

Two details are worth noting. nWithLabel becomes a nodes_where source predicate on $label, and the general .where(…) filter wraps it — the label chooses what is scanned, the filter narrows the rows that come out of it. And dedup() guards against the multigraph case, where several FOLLOWS edges between the same pair would otherwise yield the same node more than once.

A label scan reads every User. Add a secondary index on name and use nWhere instead, so the lookup is pushed down to the index.

### ​
Next steps

Writing data
USE A WRITE BATCH FOR GRAPH MUTATIONS.
Reading data
CHOOSE AN EFFICIENT SOURCE FOR A TRAVERSAL.
Traversals
FOLLOW RELATIONSHIPS AND KEEP CORRELATED VALUES.
Add parameters
SEPARATE RUNTIME VALUES FROM THE STABLE AST.

### Writing data

USE A WRITE BATCH FOR GRAPH MUTATIONS.

### Reading data

CHOOSE AN EFFICIENT SOURCE FOR A TRAVERSAL.

### Traversals

FOLLOW RELATIONSHIPS AND KEEP CORRELATED VALUES.

### Add parameters

SEPARATE RUNTIME VALUES FROM THE STABLE AST.
