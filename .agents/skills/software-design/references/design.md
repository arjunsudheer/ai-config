# Software Design Principles and Red Flags

Inspired by John Ousterhout's _A Philosophy of Software Design_. These are practical prompts for design, not rules to apply mechanically.

## Design Principles

- **Working code is not the only goal:** consider whether its design will remain understandable and easy to change.
- **Modules should be deep:** prefer modules with substantial, cohesive behavior behind a small, clear interface. This gives the caller high leverage without requiring them to learn the implementation internals. General purpose modules are deeper. It's more important for a module to have a simpler interface than a simple implementation.
- **Interfaces should be designed to make the most common usage as simple as possible:** avoid exposing rarely needed details through the main interface.
- **Separate general-purpose and special-purpose code**.
- **Different layers should have different abstractions:** put complexity behind the boundary best positioned to manage it. Pull complexity downward.
- **Define errors out of existence:** instead of throwing exceptions or returning special error codes that force callers to write extra branching logic, consider whether different code semantics can make the edge case become normal, expected behavior.
- **Comments should describe things that are not obvious from the code**.
- **Software should be designed for ease of reading, not ease of writing**.
- **Separate what matters from what doesn't matter and emphasize the things that matter**.

## Red Flags

- **Shallow module:** the interface for a class or method isn't much simpler than its implementation.
- **Information leakage:** a design decision is reflected in multiple modules.
- **Temporal decomposition:** the code structure is based on the order in which operations are executed, not on information hiding.
- **Overexposure:** an API forces callers to be aware of rarely used features in order to use commonly used features.
- **Pass-through method:** a method does almost nothing except pass its arguments to another method with a similar signature.
- **Repetition:** a nontrivial piece of code is repeated over and over.
- **Special-General mixture:** special-purpose code is not cleanly separated from general purpose code.
- **Conjoined methods:** two methods have so many dependencies that its hard to understand the implementation of one without understanding the implementation of the other.
- **Comment repeats code:** all of the information in a comment is immediately obvious from the code next to the comment.
- **Implementation documentation contaminates interface:** an interface comment describes implementation details not needed by users of the thing being documented.
- **Vague name:** the name of a variable or method is so imprecise that it doesn't convey much useful information.
- **Hard to pick name:** it is difficult to come up with a precise and intuitive name for an entity
- **Hard to describe:** in order to be complete, the documentation for a variable or method must be long.
- **Non-obvious code:** the behavior or meaning of a piece of code cannot be understood easily.

Investigate the cause and impact of a red flag before refactoring; not every occurrence warrants an abstraction or a change.
