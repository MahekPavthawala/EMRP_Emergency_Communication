# EMRP Emergency Communication System

## Experimental Results and Performance Evaluation

| Property | Description |
|---|---|
| Project | Fault-Tolerant Multi-Path Emergency Communication System for Elderly Assistance |
| Author | Mahekkumar Pavthawala |
| Institution | University of Detroit Mercy |
| Course | ELEE 5680 — Computer Networking |
| Target Project Release | v1.0.0 |
| Document Version | v1.0.0 |
| Date | December 14, 2026 |
| Protocol | EMRP v1 |
| Experimental Transactions | 240 |
| Transmission Attempts | 360 |

---

## 1. Introduction

This document presents the experimental evaluation of the Emergency Multi-Path Reliability Protocol (EMRP) emergency communication architecture.

The experimental investigation compares conventional single-path emergency communication against the proposed static-priority multipath communication architecture under controlled communication and residential power failure conditions.

The evaluation focuses on delivery confirmation, communication latency, failover recovery, retransmission overhead, and communication continuity during simulated residential power interruptions.

All experiments were conducted using the implemented Python-based UDP communication infrastructure.

---

## 2. Research Objectives

The experimental evaluation addresses the following research questions:

- Can multipath communication improve emergency delivery confirmation when the preferred communication path becomes unavailable?
- Can emergency communication continue when both residential Wi-Fi and cellular communication become unavailable?
- Can backup-powered communication infrastructure maintain emergency communication during residential power failure?
- What additional latency is introduced by acknowledgment-based communication failover?
- What retransmission overhead is associated with improved communication reliability?
- Can the proposed communication behavior be reproduced consistently across repeated experimental trials?

---

## 3. Comparative Communication Architectures

### 3.1 System A — Single-Path Communication

The baseline architecture uses residential Wi-Fi as its exclusive communication path.

```text
Emergency Device
       |
Communication Hub
       |
  Wi-Fi Gateway
       |
Emergency Server
```

If Wi-Fi becomes unavailable, the system cannot select an alternative communication path.

The transaction is classified as unconfirmed when the acknowledgment waiting interval expires.

### 3.2 System B — Static-Priority Multipath Communication

The proposed architecture provides three alternative communication paths.

```text
                 Emergency Device
                         |
                 Communication Hub
                         |
          +--------------+--------------+
          |              |              |
        Wi-Fi         Cellular         Relay
          |              |              |
          +--------------+--------------+
                         |
                  Emergency Server
```

The communication hub attempts communication according to the following fixed priority sequence:

```text
WIFI → CELLULAR → RELAY
```

Alternative communication paths are attempted when the current transmission does not produce a valid acknowledgment.

### 3.3 Controlled Comparison

Both architectures use the same:

- EMRP message structure.
- Emergency device implementation.
- Emergency server implementation.
- Acknowledgment mechanism.
- Duplicate incident detection mechanism.
- Communication gateway implementations.
- Communication delay parameters.
- Acknowledgment timeout.
- Experimental scenario definitions.
- Transaction performance measurements.

The principal independent architectural difference is the availability of alternative communication paths.

---

## 4. Experimental Environment

### 4.1 Software Environment

| Component | Configuration |
|---|---|
| Operating System | Microsoft Windows |
| Python | 3.15.0 |
| Application Protocol | EMRP v1 |
| Transport Protocol | UDP |
| Network Interface | Localhost Loopback |
| Experimental Framework | Python |
| Statistical Analysis | pandas |
| Research Visualization | matplotlib |
| Packet Inspection | Wireshark |

### 4.2 Communication Parameters

| Parameter | Value |
|---|---:|
| Wi-Fi One-Way Delay | 10 ms |
| Cellular One-Way Delay | 30 ms |
| Relay One-Way Delay | 60 ms |
| ACK Timeout | 2000 ms |
| Device Status Timeout | 8000 ms |
| Maximum Attempts per Path | 1 |
| Maximum Single-Path Attempts | 1 |
| Maximum Multipath Attempts | 3 |
| Random Packet Loss | 0% |

The configured communication delays represent controlled software-model parameters rather than measurements obtained from physical wireless networks.

Random packet loss was disabled during the final comparative evaluation to isolate the effects of deterministic communication failures.

---

## 5. Experimental Scenarios

Four scenarios were selected for the final comparative evaluation.

### 5.1 Scenario A — Normal Operation

All communication paths and residential power sources are available.

Both architectures are expected to confirm emergency delivery through Wi-Fi.

### 5.2 Scenario B — Residential Wi-Fi Failure

The residential Wi-Fi communication path is disabled.

The single-path architecture is expected to report an unconfirmed outcome.

The multipath architecture is expected to recover through cellular communication.

### 5.3 Scenario D — Dual-Path Communication Failure

Both Wi-Fi and cellular communication paths are disabled.

The single-path architecture is expected to report an unconfirmed outcome.

The multipath architecture is expected to recover through relay communication.

### 5.4 Scenario E — Residential Power Failure

Residential mains power is unavailable while hub backup power remains available.

The Wi-Fi gateway is modeled as mains-dependent and therefore becomes operationally unavailable.

The cellular and relay gateways remain independently powered within the simulation model.

The multipath architecture is expected to confirm emergency delivery through cellular communication.

### 5.5 Scenario Configuration Matrix

| Scenario | Mains | Backup | Wi-Fi Enabled | Cellular Enabled | Relay Enabled |
|---|---|---|---|---|---|
| A | ON | ON | Yes | Yes | Yes |
| B | ON | ON | No | Yes | Yes |
| D | ON | ON | No | No | Yes |
| E | OFF | ON | Yes | Yes | Yes |

In Scenario E, Wi-Fi remains administratively enabled but becomes operationally unavailable because of its modeled residential power dependency.

### 5.6 Additional Integration Scenarios

Complete hub power loss and subsequent power restoration were evaluated separately through integration testing.

These additional tests are not included in the final 240-transaction comparative dataset.

---

## 6. Experimental Design

### 6.1 Independent Variables

| Variable | Values |
|---|---|
| Routing Architecture | SINGLE_PATH, STATIC_PRIORITY |
| Experimental Scenario | A, B, D, E |

### 6.2 Dependent Variables

- Emergency delivery confirmation.
- Successful communication path.
- Successful delivery latency.
- Transaction completion time.
- Device-side elapsed time.
- Failover recovery time.
- Transmission attempt count.
- Retransmission count.
- Acknowledgment timeout count.
- Failover event count.

### 6.3 Controlled Variables

- Communication gateway delays.
- EMRP protocol version.
- Emergency payload structure.
- Acknowledgment timeout.
- Maximum attempts per path.
- Communication endpoints.
- Software execution environment.
- Random packet-loss probability.

### 6.4 Experimental Sample Size

Each scenario was evaluated using both routing architectures.

Thirty emergency transactions were generated for each scenario-architecture combination.

```text
Number of Scenarios = 4

Number of Architectures = 2

Trials per Configuration = 30

Total Transactions = 4 × 2 × 30

Total Transactions = 240
```

Each routing architecture was evaluated using 120 emergency transactions.

Each scenario was evaluated using 60 emergency transactions across both architectures.

---

## 7. Experimental Execution

The final experiment was executed using:

```powershell
python -m experiments.experiment_runner --trials 30
```

### 7.1 Experimental Session

```text
20261214T061659_ad6ee298
```

### 7.2 Execution Summary

| Measurement | Result |
|---|---:|
| Experimental Configurations | 8 |
| Trials per Configuration | 30 |
| Emergency Transactions | 240 |
| Transmission Attempts | 360 |
| Device Result Records | 240 |
| Validation Records | 240 |
| Execution Duration | 437.07 seconds |
| Validation Passes | 240 |
| Validation Failures | 0 |

### 7.3 Dataset Location

```text
results/experiments/20261214T061659_ad6ee298/
```

Archived dataset:

```text
results/experiments/EMRP_Final_Experimental_Dataset.zip
```

---

## 8. Performance Metrics

### 8.1 Delivery Confirmation Rate

Delivery confirmation rate measures the percentage of generated emergency requests for which successful delivery was confirmed.

```text
DCR = (Nconfirmed / Nrequests) × 100%
```

Where:

- Nconfirmed is the number of confirmed emergency deliveries.
- Nrequests is the total number of generated emergency requests.

### 8.2 Successful Delivery Latency

Successful delivery latency measures the elapsed time between the beginning of hub-level emergency transaction processing and reception of a valid server acknowledgment.

```text
Ldelivery = tack - tstart
```

Only successfully confirmed emergency transactions contribute to this metric.

### 8.3 Transaction Completion Time

Transaction completion time measures the duration of hub-level transaction processing regardless of whether delivery was confirmed.

```text
Tcompletion = tend - tstart
```

This metric allows comparison of both successful and unsuccessful transaction outcomes.

### 8.4 Failover Recovery Time

Failover recovery time measures the elapsed time between detection of the first unsuccessful transmission attempt and reception of a successful acknowledgment.

```text
Trecovery = tack - tfirst_failure
```

This metric is calculated only for successful failover transactions.

### 8.5 Retransmission Count

For an emergency transaction with at least one transmission attempt:

```text
Nretransmissions = Nattempts - 1
```

Transactions with zero transmission attempts have zero retransmissions.

### 8.6 Retransmission Overhead

For the final comparative dataset:

```text
Overhead = (Nretransmissions / Nrequests) × 100%
```

Because every emergency transaction in the final comparative dataset initiates at least one transmission attempt, this is equivalent to:

```text
Overhead = ((Nattempts - Nrequests) / Nrequests) × 100%
```

This metric measures additional emergency transmission attempts rather than total transmitted network bytes.

### 8.7 Mean Transmission Attempts

```text
Mean Attempts = Nattempts / Nrequests
```

This metric represents the average number of hub-initiated emergency transmission attempts per original request.

---

## 9. Overall Experimental Results

### 9.1 Consolidated Results

| Performance Metric | Observed Result |
|---|---:|
| Emergency Transactions | 240 |
| Confirmed Deliveries | 150 |
| Unconfirmed Deliveries | 90 |
| Transmission Attempts | 360 |
| Retransmissions | 120 |
| ACK Timeouts | 210 |
| Successful Failover Transactions | 90 |
| Validation Passes | 240 |
| Validation Failures | 0 |

### 9.2 Architecture-Level Comparison

| Performance Metric | System A: Single-Path | System B: Multipath |
|---|---:|---:|
| Emergency Transactions | 120 | 120 |
| Confirmed Deliveries | 30 | 120 |
| Unconfirmed Deliveries | 90 | 0 |
| Delivery Confirmation Rate | 25% | 100% |
| Transmission Attempts | 120 | 240 |
| Retransmissions | 0 | 120 |
| ACK Timeouts | 90 | 120 |
| Successful Failover Transactions | 0 | 90 |
| Mean Attempts per Request | 1.0 | 2.0 |
| Retransmission Overhead | 0% | 100% |

The proposed architecture confirmed 90 additional emergency deliveries compared with the single-path baseline under the selected experimental conditions.

---

## 10. Scenario-Level Experimental Results

| Scenario | Architecture | Requests | Confirmed | Unconfirmed | Successful Path | Total Attempts |
|---|---|---:|---:|---:|---|---:|
| A | Single-Path | 30 | 30 | 0 | WIFI | 30 |
| A | Multipath | 30 | 30 | 0 | WIFI | 30 |
| B | Single-Path | 30 | 0 | 30 | NONE | 30 |
| B | Multipath | 30 | 30 | 0 | CELLULAR | 60 |
| D | Single-Path | 30 | 0 | 30 | NONE | 30 |
| D | Multipath | 30 | 30 | 0 | RELAY | 90 |
| E | Single-Path | 30 | 0 | 30 | NONE | 30 |
| E | Multipath | 30 | 30 | 0 | CELLULAR | 60 |
| Total | Both | 240 | 150 | 90 | — | 360 |

All scenario-architecture combinations produced their expected deterministic communication outcomes.

---

## 11. Delivery Confirmation Analysis

### 11.1 Scenario-Level Confirmation Rates

| Scenario | Single-Path | Multipath | Improvement |
|---|---:|---:|---:|
| A | 100% | 100% | 0 percentage points |
| B | 0% | 100% | 100 percentage points |
| D | 0% | 100% | 100 percentage points |
| E | 0% | 100% | 100 percentage points |
| Overall | 25% | 100% | 75 percentage points |

### 11.2 Absolute Improvement

```text
Absolute Improvement = DCRmultipath - DCRsingle

Absolute Improvement = 100% - 25%

Absolute Improvement = 75 percentage points
```

### 11.3 Relative Improvement

```text
Relative Improvement =
    ((DCRmultipath - DCRsingle) / DCRsingle) × 100%

Relative Improvement =
    ((100 - 25) / 25) × 100%

Relative Improvement = 300%
```

The proposed architecture achieved four times the observed delivery confirmation rate of the baseline architecture across the equally weighted experimental scenarios.

### 11.4 Interpretation

Both architectures demonstrated equivalent delivery confirmation during normal operation.

The primary advantage of the multipath architecture appeared when the preferred communication path became unavailable.

The single-path architecture could not recover from the selected Wi-Fi failures.

The multipath architecture recovered through cellular or relay communication, depending on the remaining available paths.

The overall confirmation rate depends on the equal weighting assigned to the four experimental scenarios. It should not be interpreted as an estimate of real-world emergency communication reliability.

### 11.5 Associated Research Figure

```text
results/analysis/confirmation_pct.png
results/analysis/confirmation_pct.pdf
```

Figure title: Delivery Confirmation Rate Comparison.

---

## 12. Successful Delivery Latency Analysis

### 12.1 Mean Successful Delivery Latency

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| A | 22.076 ms | 21.882 ms |
| B | N/A | 2069.834 ms |
| D | N/A | 4138.608 ms |
| E | N/A | 2068.869 ms |

N/A indicates that no successful emergency delivery was confirmed.

Unconfirmed transactions are not assigned a successful delivery latency of zero.

### 12.2 Normal Operation

The difference between the two architectures during normal operation was:

```text
Difference = 22.076 - 21.882

Difference = 0.194 ms
```

Both architectures completed successful Wi-Fi communication in approximately 22 ms.

The observed difference is small and does not independently establish a statistically significant latency advantage for either architecture.

### 12.3 Wi-Fi Failure

The multipath architecture confirmed emergency delivery through cellular communication with a mean latency of:

```text
2069.834 ms
```

Most of the observed latency resulted from the initial Wi-Fi acknowledgment timeout.

### 12.4 Dual-Path Failure

The multipath architecture confirmed emergency delivery through relay communication with a mean latency of:

```text
4138.608 ms
```

The increased latency resulted primarily from two unsuccessful transmission attempts preceding successful relay communication.

### 12.5 Residential Power Failure

The multipath architecture confirmed emergency delivery through cellular communication with a mean latency of:

```text
2068.869 ms
```

This result is consistent with the Wi-Fi failure scenario because both conditions require one unsuccessful Wi-Fi attempt followed by successful cellular communication.

### 12.6 Associated Research Figure

```text
results/analysis/delivery_mean_ms.png
results/analysis/delivery_mean_ms.pdf
```

Figure title: Mean Successful Delivery Latency.

---

## 13. Transaction Completion Time Analysis

### 13.1 Mean Transaction Completion Time

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| A | 22.076 ms | 21.882 ms |
| B | 2008.570 ms | 2069.834 ms |
| D | 2005.636 ms | 4138.608 ms |
| E | 2006.850 ms | 2068.869 ms |

For the successful multipath transactions, the recorded completion time corresponds to successful transaction completion.

For unsuccessful single-path transactions, the completion time represents termination following the acknowledgment timeout.

### 13.2 Additional Completion Time

| Scenario | Multipath Minus Single-Path |
|---|---:|
| A | -0.194 ms |
| B | 61.264 ms |
| D | 2132.972 ms |
| E | 62.019 ms |

### 13.3 Interpretation

Under Wi-Fi failure, the multipath architecture required approximately 61 ms of additional mean completion time relative to the unsuccessful single-path transaction.

During residential power failure, the corresponding additional completion time was approximately 62 ms.

Under dual-path failure, the additional completion time exceeded two seconds because cellular communication also required an acknowledgment timeout before relay communication was attempted.

A shorter completion time for an unsuccessful single-path transaction does not represent superior successful delivery performance.

### 13.4 Associated Research Figure

```text
results/analysis/completion_mean_ms.png
results/analysis/completion_mean_ms.pdf
```

Figure title: Mean Transaction Completion Time.

---

## 14. Failover Recovery Analysis

### 14.1 Mean Failover Recovery Time

| Scenario | Successful Failover Path | Mean Recovery Time |
|---|---|---:|
| A | Not Required | N/A |
| B | CELLULAR | 62.146 ms |
| D | RELAY | 2130.050 ms |
| E | CELLULAR | 62.152 ms |

### 14.2 Cellular Recovery

Following detection of Wi-Fi failure, successful cellular communication required approximately 62 ms.

The recovery interval is substantially shorter than the total emergency delivery latency because the initial Wi-Fi acknowledgment timeout is excluded from the recovery measurement.

### 14.3 Relay Recovery

The dual-path failure scenario required approximately 2130 ms of recovery time following detection of the first unsuccessful transmission attempt.

This interval includes the subsequent cellular acknowledgment timeout and successful relay communication.

### 14.4 Recovery Timing Interpretation

The recovery results demonstrate that acknowledgment timeout configuration is a major contributor to emergency communication latency.

Reducing failure detection time could potentially improve emergency delivery latency, although overly aggressive timeout values could introduce unnecessary retransmissions when communication is delayed rather than unavailable.

### 14.5 Associated Research Figure

```text
results/analysis/recovery_mean_ms.png
results/analysis/recovery_mean_ms.pdf
```

Figure title: Mean Failover Recovery Time.

---

## 15. Retransmission Overhead Analysis

### 15.1 Scenario-Level Transmission Attempts

| Scenario | Single-Path Attempts per Request | Multipath Attempts per Request |
|---|---:|---:|
| A | 1 | 1 |
| B | 1 | 2 |
| D | 1 | 3 |
| E | 1 | 2 |

### 15.2 Scenario-Level Retransmissions

| Scenario | Single-Path Retransmissions | Multipath Retransmissions |
|---|---:|---:|
| A | 0 | 0 |
| B | 0 | 30 |
| D | 0 | 60 |
| E | 0 | 30 |
| Total | 0 | 120 |

### 15.3 Scenario-Level Overhead

| Scenario | Single-Path | Multipath |
|---|---:|---:|
| A | 0% | 0% |
| B | 0% | 100% |
| D | 0% | 200% |
| E | 0% | 100% |
| Overall | 0% | 100% |

### 15.4 Overall Multipath Overhead

```text
Overhead = ((240 - 120) / 120) × 100%

Overhead = 100%
```

The multipath architecture generated twice as many hub-initiated emergency transmission attempts as the single-path architecture across the selected experimental scenarios.

### 15.5 Confirmed Deliveries per Transmission Attempt

A supplementary attempt-level efficiency measurement is:

```text
Attempt Efficiency = Nconfirmed / Nattempts
```

For the single-path architecture:

```text
Attempt Efficiency = 30 / 120

Attempt Efficiency = 25%
```

For the multipath architecture:

```text
Attempt Efficiency = 120 / 240

Attempt Efficiency = 50%
```

Although the multipath architecture generated more transmission attempts, it also produced a greater number of confirmed emergency deliveries per hub-initiated attempt.

This metric does not represent physical channel utilization, network throughput, or energy efficiency.

### 15.6 Associated Research Figure

```text
results/analysis/overhead_pct.png
results/analysis/overhead_pct.pdf
```

Figure title: Retransmission Overhead Comparison.

---

## 16. Successful Communication Path Distribution

### 16.1 Single-Path Architecture

| Outcome | Transactions | Percentage of Requests |
|---|---:|---:|
| WIFI | 30 | 25% |
| CELLULAR | 0 | 0% |
| RELAY | 0 | 0% |
| UNCONFIRMED | 90 | 75% |

### 16.2 Multipath Architecture

| Outcome | Transactions | Percentage of Requests |
|---|---:|---:|
| WIFI | 30 | 25% |
| CELLULAR | 60 | 50% |
| RELAY | 30 | 25% |
| UNCONFIRMED | 0 | 0% |

### 16.3 Interpretation

Cellular communication provided successful delivery during both residential Wi-Fi failure and residential power failure.

Relay communication provided successful delivery when both Wi-Fi and cellular communication were unavailable.

All three communication paths contributed to the observed multipath delivery confirmation rate.

The path distribution reflects the deliberately selected experimental scenario frequencies and should not be interpreted as a real-world communication path usage distribution.

---

## 17. Mathematical Communication Reliability Model

### 17.1 Single-Path Reliability

Let pW represent the probability that a Wi-Fi transmission produces a valid delivery acknowledgment.

The idealized single-path confirmation probability is:

```text
Rsingle = pW
```

### 17.2 Multipath Reliability

Let:

```text
pW = Wi-Fi attempt success probability

pC = Cellular attempt success probability

pR = Relay attempt success probability
```

Assuming statistically independent path outcomes and sufficient hub power and server availability:

```text
Rmultipath =
    pW
    + (1 - pW)pC
    + (1 - pW)(1 - pC)pR
```

The equivalent expression is:

```text
Rmultipath =
    1 - (1 - pW)(1 - pC)(1 - pR)
```

The model describes successful confirmation through at least one of the three sequentially attempted communication paths.

### 17.3 Conditional Reliability Model

Without assuming independent path outcomes:

```text
Rmultipath =
    P(W)
    + P(not W and C)
    + P(not W and not C and R)
```

This representation accommodates correlated communication failures.

The conditional formulation is particularly relevant to residential power interruptions and shared communication infrastructure.

### 17.4 Common-Mode Failure Considerations

Multipath communication cannot independently resolve every failure condition.

The communication hub, emergency server, and emergency device remain common components of the architecture.

If a common component becomes unavailable, all communication paths may become ineffective.

Consequently, path diversity must not be confused with complete system redundancy.

### 17.5 Relationship to Experimental Results

The final comparative experiments represent deterministic path availability conditions rather than independently sampled communication success probabilities.

The mathematical reliability model provides a theoretical framework for understanding the potential benefit of path diversity.

The final dataset does not establish empirical values for independent real-world path failure probabilities.

---

## 18. Mathematical Transmission Attempt Model

For sequential multipath communication with a maximum of three attempts, the expected number of attempts under independent path outcomes is:

```text
E[N] =
    1
    + (1 - pW)
    + (1 - pW)(1 - pC)
```

The first attempt is always initiated when the hub is operational.

The second attempt is initiated when Wi-Fi fails.

The third attempt is initiated when both Wi-Fi and cellular attempts fail.

For the selected deterministic experimental scenarios:

```text
Scenario A: N = 1

Scenario B: N = 2

Scenario D: N = 3

Scenario E: N = 2
```

With equal scenario weighting:

```text
E[N] = (1 + 2 + 3 + 2) / 4

E[N] = 2
```

The experimentally observed multipath transmission attempt count was:

```text
Observed Mean Attempts = 240 / 120

Observed Mean Attempts = 2
```

The observed attempt count agrees with the deterministic routing model.

---

## 19. Mathematical Latency Model

### 19.1 Successful Communication Without Failover

The nominal communication latency through path i is:

```text
Tdelivery ≈ 2di + Tprocessing
```

Where:

- di represents the configured one-way gateway delay.
- Tprocessing represents software processing and scheduling overhead.

### 19.2 Successful Communication Following Failover

For successful delivery on attempt k, assuming all previous attempts terminate through acknowledgment timeout:

```text
Tdelivery ≈ (k - 1)Tack + 2dk + Tprocessing
```

### 19.3 Nominal Latency Predictions

| Scenario | Successful Path | Previous Timeouts | Nominal Latency |
|---|---|---:|---:|
| A | WIFI | 0 | 20 ms |
| B | CELLULAR | 1 | 2060 ms |
| D | RELAY | 2 | 4120 ms |
| E | CELLULAR | 1 | 2060 ms |

### 19.4 Comparison with Experimental Measurements

| Scenario | Nominal Latency | Observed Multipath Mean | Difference |
|---|---:|---:|---:|
| A | 20 ms | 21.882 ms | 1.882 ms |
| B | 2060 ms | 2069.834 ms | 9.834 ms |
| D | 4120 ms | 4138.608 ms | 18.608 ms |
| E | 2060 ms | 2068.869 ms | 8.869 ms |

### 19.5 Relative Difference

```text
Relative Difference =
    ((Tobserved - Tnominal) / Tnominal) × 100%
```

| Scenario | Relative Difference |
|---|---:|
| A | 9.410% |
| B | 0.477% |
| D | 0.452% |
| E | 0.431% |

The nominal model excludes processing and scheduling overhead.

The observed measurements remain consistent with the configured communication delays and acknowledgment timeout behavior.

The larger relative difference during normal operation results from the smaller nominal latency denominator.

---

## 20. Power-Aware Communication Results

### 20.1 Residential Power Failure

Scenario E demonstrates the effect of combining backup-powered hub operation with alternative communication paths.

| Metric | Single-Path | Multipath |
|---|---:|---:|
| Emergency Transactions | 30 | 30 |
| Confirmed Deliveries | 0 | 30 |
| Confirmation Rate | 0% | 100% |
| Hub Power Source | BACKUP | BACKUP |
| Successful Path | NONE | CELLULAR |
| Mean Completion Time | 2006.850 ms | 2068.869 ms |

Backup power alone does not restore communication when the only available routing option depends on failed residential infrastructure.

The proposed architecture combines modeled backup power with alternative communication paths.

### 20.2 Complete Hub Power Loss

A separate integration test evaluated complete loss of residential mains and hub backup power.

| Measurement | Observed Result |
|---|---|
| Hub Power Source | NONE |
| Transmission Attempts | 0 |
| Server ACK Received | No |
| Device Status Received from Hub | No |
| Device Outcome | UNCONFIRMED |
| Device Elapsed Time | 8003.169 ms |

This result establishes an important limitation of the architecture.

Communication path diversity cannot maintain emergency communication when the communication hub itself is unavailable.

### 20.3 Power Restoration

Following restoration of simulated power availability, a new emergency request was successfully delivered through Wi-Fi.

| Measurement | Observed Result |
|---|---|
| Hub Power Source | MAINS |
| Successful Path | WIFI |
| Transmission Attempts | 1 |
| Hub Delivery Latency | 23.394 ms |
| Device Elapsed Time | 24.046 ms |
| Final Status | DELIVERED |

Persistent recovery of previously unconfirmed requests is not implemented.

### 20.4 Energy Measurement Limitations

The experimental system models power availability rather than physical electrical energy consumption.

The configured energy-cost parameters are not used by the implemented routing engine.

No conclusions concerning battery lifetime, physical power consumption, or energy-optimal routing are established by these experiments.

---

## 21. Statistical Analysis

### 21.1 Descriptive Statistics

The performance analysis framework generates the following descriptive statistics:

- Sample count.
- Arithmetic mean.
- Median.
- Sample standard deviation.
- Minimum.
- Maximum.
- 95th percentile.

The complete numerical statistical results are maintained in:

```text
results/analysis/latency_statistics.csv
```

### 21.2 Arithmetic Mean

For n measured observations:

```text
Mean = (x1 + x2 + ... + xn) / n
```

### 21.3 Sample Standard Deviation

```text
s = sqrt(sum((xi - Mean)^2) / (n - 1))
```

Sample standard deviation describes the variation of repeated measurements around their arithmetic mean.

### 21.4 Median

The median represents the central value of the ordered measurement distribution.

It provides an additional descriptive measure that is less sensitive to extreme timing observations than the arithmetic mean.

### 21.5 95th Percentile

The 95th percentile describes the measurement value below which approximately 95% of the observed samples fall.

This statistic is useful for evaluating elevated transaction latency beyond average behavior.

### 21.6 Statistical Interpretation

The thirty repeated trials per configuration provide repeated observations of the implemented software behavior.

The experiments were conducted using deterministic communication availability conditions within the same software environment.

The repeated trials primarily evaluate reproducibility and timing variation.

They do not constitute independently sampled real-world emergency events.

No statistical significance claim or confidence interval is established in this report.

---

## 22. Packet-Level Experimental Corroboration

Wireshark packet captures were used to corroborate selected application-level experimental outcomes.

### 22.1 Wi-Fi Failure

Packet inspection demonstrated:

- Initial emergency transmission through Wi-Fi.
- Absence of a matching Wi-Fi acknowledgment.
- Cellular retransmission following the acknowledgment timeout.
- Emergency forwarding through cellular.
- Server acknowledgment.
- Delivery-status notification.

The measured interval between the initial Wi-Fi attempt and cellular retransmission was approximately 2002.459 ms in the documented integration capture.

### 22.2 Residential Power Failure

A documented residential power failure integration capture produced a packet-level transaction duration of approximately 2074.252 ms.

The corresponding application-level device elapsed time was approximately 2074.404 ms.

The difference was approximately 0.152 ms.

### 22.3 Complete Hub Power Loss

The corresponding integration capture contained the device-to-hub emergency request but no matching gateway forwarding, acknowledgment, or delivery-status notification.

Application records confirmed that zero transmission attempts were initiated.

### 22.4 Interpretation

The packet captures provide supporting evidence that the communication transactions were executed through actual UDP datagram exchanges rather than generated exclusively through analytical calculations.

The captures do not represent independent physical wireless communication measurements.

---

## 23. Reliability–Latency–Overhead Trade-Off

The principal research finding is that increased communication path diversity improves observed delivery confirmation under the selected failure conditions while introducing additional retransmission and timeout-related costs.

### 23.1 Reliability Benefit

```text
Single-Path Confirmation Rate = 25%

Multipath Confirmation Rate = 100%

Improvement = 75 percentage points
```

### 23.2 Transmission Cost

```text
Single-Path Mean Attempts = 1

Multipath Mean Attempts = 2
```

### 23.3 Normal Operation Cost

During normal communication, both architectures required one transmission attempt and approximately 22 ms of successful delivery latency.

No additional retransmissions were required by the multipath architecture.

### 23.4 Failure Recovery Cost

During Wi-Fi failure, the proposed architecture incurred one additional transmission attempt and approximately two seconds of timeout-related latency.

During dual-path failure, it incurred two additional transmission attempts and approximately four seconds of timeout-related latency.

### 23.5 Engineering Interpretation

The implemented architecture prioritizes obtaining delivery confirmation over minimizing transmission attempts when communication failures occur.

This design introduces additional communication effort only when the preferred path does not produce a valid acknowledgment.

For emergency communication applications, the trade-off motivates further investigation into adaptive failure detection and path selection.

The current experiments do not establish whether the measured response times satisfy any particular medical or emergency communication standard.

---

## 24. Research Hypothesis Evaluation

| Research Hypothesis | Experimental Finding | Evaluation |
|---|---|---|
| Multipath communication improves delivery confirmation during Wi-Fi failure | 100% versus 0% in Scenario B | Supported |
| A tertiary relay path enables recovery during dual-path failure | 100% versus 0% in Scenario D | Supported |
| Backup power and path diversity support communication during residential power failure | 100% versus 0% in Scenario E | Supported |
| Multipath routing introduces no additional attempts during normal operation | Both architectures required one attempt | Supported |
| Timeout-based failover increases successful delivery latency relative to normal operation | Cellular and relay recovery required additional timeout intervals | Supported |
| Multipath routing introduces retransmission overhead during failures | Multipath overhead ranged from 100% to 200% in failure scenarios | Supported |
| Multipath communication guarantees delivery under every failure condition | Complete hub power loss prevented communication | Not supported |

These evaluations apply to the implemented prototype and selected experimental conditions.

They are descriptive experimental findings rather than formal statistical hypothesis tests.

---

## 25. Threats to Validity

### 25.1 Internal Validity

Operating system scheduling, process execution timing, console output, and software processing overhead may influence measured communication latency.

The use of identical software components and communication parameters reduces architectural differences unrelated to routing behavior.

### 25.2 External Validity

The experimental architecture operates through localhost UDP communication.

Physical Wi-Fi, cellular, and low-power wireless relay networks may exhibit substantially different latency, loss, interference, coverage, and availability characteristics.

The observed experimental confirmation rates cannot be directly generalized to deployed emergency communication systems.

### 25.3 Construct Validity

Delivery confirmation is defined as reception of a valid EMRP server acknowledgment.

It does not represent emergency responder arrival, medical assistance completion, or clinical effectiveness.

Retransmission overhead measures additional emergency transmission attempts rather than complete network traffic or energy consumption.

### 25.4 Statistical Conclusion Validity

The experiments use deterministic communication failures and thirty repeated transactions per configuration.

The resulting measurements demonstrate repeatability within the experimental environment.

They do not establish population-level reliability estimates or statistically significant differences between closely spaced latency measurements.

### 25.5 Scenario Weighting

Each experimental scenario receives equal weight in the overall comparison.

Actual communication failures may occur with substantially different probabilities.

The overall 25% and 100% confirmation rates are therefore specific to the experimental scenario distribution.

---

## 26. Experimental Reproducibility

### 26.1 Original Dataset

```text
results/experiments/EMRP_Final_Experimental_Dataset.zip
```

### 26.2 Reproduce the Experiment

```powershell
python -m experiments.experiment_runner --trials 30
```

### 26.3 Reproduce the Statistical Analysis

```powershell
python -m experiments.performance_analysis ".\results\experiments\EMRP_Final_Experimental_Dataset.zip" --output-dir ".\results\analysis_reproduction"
```

### 26.4 Principal Analysis Outputs

```text
audit.json
scenario_summary.csv
latency_statistics.csv
confirmation_pct.png
confirmation_pct.pdf
delivery_mean_ms.png
delivery_mean_ms.pdf
completion_mean_ms.png
completion_mean_ms.pdf
recovery_mean_ms.png
recovery_mean_ms.pdf
overhead_pct.png
overhead_pct.pdf
```

Repeated experimental executions should produce the same expected deterministic transaction outcomes when the default experimental conditions are maintained.

Measured latency values may vary between executions.

---

## 27. Future Experimental Extensions

Potential future investigations include:

- Random and burst packet-loss evaluation.
- Correlated communication path failures.
- Complete communication path unavailability.
- Selective acknowledgment loss.
- Persistent emergency message recovery.
- Adaptive acknowledgment timeout estimation.
- Continuous heartbeat-based path availability monitoring.
- Adaptive cost-based communication path selection.
- Concurrent emergency device operation.
- Physical wireless communication integration.
- Physical battery consumption measurements.
- Larger experimental datasets.
- Statistical confidence interval estimation.
- Comparison with alternative communication reliability mechanisms.

These extensions would broaden the experimental evaluation beyond the current deterministic proof-of-concept scope.

---

## 28. Conclusion

The final experimental evaluation compared single-path and static-priority multipath emergency communication using 240 emergency transactions across eight experimental configurations.

All 240 transactions satisfied their predefined experimental acceptance criteria.

The single-path architecture confirmed 30 of 120 emergency requests, while the multipath architecture confirmed all 120 requests under the selected deterministic experimental conditions.

The resulting delivery confirmation rates were 25% and 100%, respectively, representing an absolute improvement of 75 percentage points.

The multipath architecture successfully recovered through cellular communication during Wi-Fi and residential power failures and through relay communication during simultaneous Wi-Fi and cellular failures.

Normal communication required approximately 22 ms of successful delivery latency in both architectures.

Cellular failover required approximately 2.07 seconds, while relay failover required approximately 4.14 seconds.

The additional latency was primarily associated with acknowledgment timeout intervals rather than the communication gateway forwarding delays.

The proposed architecture introduced an overall retransmission overhead of 100% across the equally weighted experimental scenarios.

These results demonstrate the functional feasibility of combining application-layer reliability, communication path diversity, and simulated backup-powered operation within a modular emergency communication prototype.

Further development and physical network validation are required before the architecture can be considered for operational emergency assistance applications.

---

## Author

Mahekkumar Pavthawala

Graduate Student — Electrical and Computer Engineering

University of Detroit Mercy

Fall 2026

**End of Experimental Results and Performance Evaluation**