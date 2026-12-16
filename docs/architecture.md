# Architecture

The toolkit has two independent layers: a local Markdown skill registry and a JSON dependency planner. The registry discovers and validates metadata, while the planner produces a deterministic dependency-respecting task order. Neither layer invokes a model, external service or tool. Future adapters must define explicit permissions, timeouts, error handling, and integration tests before they are considered supported. A workflow plan is not a record of completed work.
