# Investigation

Define the question the answer must settle. Check the relevant version, environment, inputs and observed effect. Choose the next observation by how much it could change the conclusion. Use authorized, isolated probes where possible. If a probe would affect a live system or other people's data, first look for evidence or a safe equivalent within the assignment.

## Diagnosis

Separate the symptom, its impact and the proposed explanation. Reproduce the reported conditions where feasible and compare with a case expected to work. For each credible competing cause, identify a prediction that differs. Trace the earliest point where those predictions diverge. Preserve the inputs, method, observed result and limits of the comparison. A single successful attempt can leave an intermittent failure unexplained.

For example, if a client receives two notifications, distinguish repeated publication from repeated delivery. Compare event identities at publication and receipt for the same action, after verifying what an identity means across retries. If only a client trace exists, it may establish two receipts without identifying which layer duplicated the event.

Continue while an available check can materially change the answer. If the cause remains unknown, identify which explanations survive and what observation could separate them. Report when the evidence shows no confirmed issue or no need for a change.

## Feasibility and comparison

Establish the decision, mandatory constraints and comparison criteria before ranking alternatives. Include the current or simplest viable approach when it answers the question. Use the same representative scenarios and workload for each option. Show where an option violates a constraint, lacks evidence or imposes a cost. Keep a user-mandated constraint in force unless the user reopens it.

Test the assumption most likely to reverse the ranking. For a speed claim, measure the relevant operation against a stated baseline under comparable conditions, checking result equivalence and preserved guarantees. For example, find out how much latency a cache could remove and whether the client can tolerate stale results. A faster lookup may leave the slow part of the user action unchanged.

Recommend a choice when supported. Give the decisive observation, tradeoff and condition for reconsidering. Otherwise specify the missing evidence and how the decision depends on it. If the user reserved the decision, leave it with them.

## Consequential architecture

When asked to investigate architecture, evaluate the design itself. In a change brief, do this only for an architectural choice being settled here. Consider consequences such as a new ownership boundary, a lasting public contract or a costly migration. Compare responsibilities, coupling, failure behavior, simplicity and maintenance costs. Trace a plausible next change to find decisions that would need to stay synchronized. Use focused probes or short sketches when needed.

Before treating a consequential choice as settled, give a separate reviewer in a clean context the question, constraints, options, underlying evidence and decision criteria. Use [the independence procedure](independence.md). Ask them to test the decisive assumption and find a realistic failure or simpler viable design. Keep this assessment separate from the checks on the brief. Examine objections against the evidence, obtain fresh independent judgment for unresolved material disputes and recheck material changes to the choice. If the assessment cannot be completed, report the findings and identify the decision that remains open.

## Deliver findings

Answer in the requested form and language. Include the question, hypotheses or options examined, evidence with reproducible conditions and sources, decisive observation, conclusion and limits. Identify what could overturn the conclusion. A standalone report ends the investigation. Any subsequent change needs a complete brief and explicit acceptance.
