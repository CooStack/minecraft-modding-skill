### 4. Build a knowledge base before using another mod's API

If the user wants extension work based on another mod's API, do not start implementation immediately.

Required sequence:

1. Parse the user request into a concrete implementation plan.
2. Identify the exact dependency version, loader, mapping set, and Minecraft version.
3. Build a focused knowledge base for the target mod from the best available sources.
4. Implement only after the API surface and conventions are understood.

Preferred knowledge sources:

1. The dependency version already used by the user project
2. The resolved target jar and any attached sources
3. The target mod's GitHub repository, favoring the exact compatible version or newest compatible branch
4. Official mod documentation, wiki, examples, or API docs

When building the knowledge base, capture at minimum:

- Public entry points and registries
- Required init timing and event hooks
- Expected side restrictions
- Capability, component, attachment, or data access patterns
- Serialization or codec expectations
- Network sync requirements
- Extension points and lifecycle constraints

Implementation should follow the target mod's documented patterns as closely as practical.

