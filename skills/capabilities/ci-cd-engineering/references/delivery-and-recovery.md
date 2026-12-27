# Delivery and Recovery

## Artifact Identity

Identify the exact artifact, operation, and destination. Establish which approvals and checks apply to publication, deployment, and user exposure. Verify each operation against the approved scope before proceeding, since these actions can have different owners and consequences.

Trace the artifact to a trusted producer, source revision, build inputs, and successful checks. Verify its immutable identity against trusted evidence, including signatures or attestations where required. A mutable tag or a checksum from an untrusted source cannot establish provenance.

Promote the verified artifact unchanged where possible. If it is rebuilt or transformed, compare the inputs and configuration of both builds and link the resulting artifact identities. Repeat checks affected by the differences and verify the final deliverable.

## Deployment Controls

Confirm the effective environment rules, authorized identity, current deployed version, and intended target. Serialize conflicting changes and verify that no later operation supersedes the approved candidate. Reconcile any partially completed work before starting another deployment.

- **Access and Isolation.** Restrict access to the intended audience and protect credentials, data, and network resources. Define how temporary environments expire.
- **Rollout.** Establish the audience, health signals, observation period, stop conditions, and authority to expand exposure. Use project thresholds and representative traffic.
- **Compatibility.** Check old and new versions against existing clients, transitional schemas, stored data, and queued work. Determine whether published versions can be withdrawn and whether consumers can retain them.
- **Recovery.** Identify the last safe recovery point and verify prerequisites before changing persistent state. Rehearse recovery in an isolated environment when the risk warrants it.

## Verification and Recovery

Verify the deployed artifact and configuration on each affected target. Compare health and user-visible behavior with the agreed baseline over the observation period. Keep exposure limited when telemetry is missing, traffic is unrepresentative, or the outcome remains uncertain.

When a stop condition occurs, pause further promotion within the authorized scope. A remote operation can continue after a runner timeout. Reconcile operation records, target versions, and persistent changes before deciding whether any step is safe to repeat.

- Limit exposure when doing so contains the impact. Check for outstanding effects on data and dependent systems.
- Redeploy a previous verified artifact only when it remains compatible with the current state. Otherwise evaluate a forward correction.
- Obtain the required authority for data restoration. Identify writes since the recovery point and determine how to preserve or reconcile them before restoring a backup.

Verify recovery against the same targets and acceptance criteria used for rollout. Confirm the resulting version, exposure, and residual impact. Identify any outstanding reconciliation before resuming promotion.
