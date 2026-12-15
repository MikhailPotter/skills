# Checks at the consumer boundary

Identify whose observable result defines success. A developer installs a package, a running program calls an API, another component reads stored data. Follow the relevant path through to that consumer. Choose checks according to what the request promises.

| Promise | Establish in the brief | Observation that can distinguish success |
|---|---|---|
| New interface | First real action, input, result, relevant error or side effect. Record any mandated API shape. | Exercise the public entry point from a minimal client. Where the signature is open, describe the scenario and expected result without inventing syntax. |
| Distribution | Supported artifacts, imports, versions and environments. | Install the built artifact in a clean client without access to the source tree. Use the advertised export. |
| Compatibility | Supported clients, versions and properties that must survive unchanged. | Rebuild an unchanged client against the new package. For binary compatibility, also run an already-built client. Compare behavior on representative inputs. |
| Errors and ownership | Observable failure, resource ownership, post-failure state, effects of repetition. | Capture initial values and resources. Trigger the failure through the public path. Observe the error, remaining state and any effects of retry. |
| Stored data and events | Old readers or writers, format versions, transition period, order and duplication guarantees. | Use representative old data or a recorded sequence. Observe what the downstream consumer reads, including after a round trip when promised. |
| Speed or resource limits | Operation, workload, comparison baseline, environment, success criterion and preserved behavior. | Compare like runs with matching results. State which inputs and conditions the measurement covers. |

For a new library with no code or history, a concrete example for its first consumer can suffice. Establish legacy obligations only where supported. For an existing library, passing internal tests can coexist with a missing export or broken client. Name unavailable client evidence. An empty local search cannot rule out external clients.

## Example of a decision that changes acceptance

Suppose a settings reader promises to distinguish a missing key from an empty string. A caller applies its default only when the key is missing. The new release also applies it for an empty string. Separately, explicit `null` survives a round trip in one format and triggers the default in another. Check each observation against the relevant versions before asking about policy.

If policy for `null` is genuinely open, a useful question is “Should explicit null keep each format's current behavior? I recommend preserving it for this fix because existing files would keep their meaning. Making the formats identical simplifies the rule, but changes the result for at least one group of readers. I'd revisit that if all readers already support a single agreed interpretation.”

If the user chooses preservation, record that decision and the exclusion of normalization. Specify an unchanged client's results for missing, empty and ordinary strings against the last supported behavior. For `null`, capture the current result in each supported format **before** changing the reader and compare each format with its own baseline. Pin versions, example inputs and the public way to repeat the checks. Leave the internal representation open.
