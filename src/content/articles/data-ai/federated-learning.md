> **Federated learning** trains a shared model without collecting raw data in one place. Each device or organization trains on its own data and sends only model updates, which a server combines, typically by averaging. It keeps raw data local, which helps with privacy and data ownership, but updates can still leak information, and when clients' data differ a single shared model fits no one perfectly.

Sellers' phones hold their own listing drafts, photos and price history. Collecting everything on a server is simple and also a risk: more to protect, more to be breached and more people who never agreed to share. Federated learning trains on the phones. McMahan and colleagues, who named the approach, described it as the federated learning of deep networks based on iterative model averaging.

## The Loop

1. The server sends the current model to a set of clients
2. Each client trains it on its own data for a few steps
3. Each client returns its updated weights, not its data
4. The server averages the updates, weighted by how much data each client has, to form the new model
5. Repeat

This is **federated averaging**, or FedAvg. The server never sees a listing, only weights. In McMahan and colleagues' experiments, covering five model architectures and four datasets, it cut the required communication rounds by 10 to 100 times compared with synchronized SGD, because each client does many local steps per round.

Two settings are common. **Cross-device** federated learning involves millions of phones, each with little data and unreliable connections, of which a small fraction take part in any round. **Cross-silo** involves a few organizations, such as hospitals or campuses, each with a lot of data and reliable servers.

## An Experiment

We simulated 20 clients, each with 40 labeled examples, 20 inputs and a logistic regression for "will this listing sell". We compared four ways to train and scored each on held-out data from every client. In the first case, all clients' data follow the same pattern. In the second, each client has its own pattern: its own weights and baseline, as when each campus has a different price culture.

| Method | Same Pattern Everywhere | Each Client Has Its Own Pattern |
| --- | --- | --- |
| Each client trains alone | 74.2% | 83.4% |
| Centralized training on pooled data | 84.2% | 82.0% |
| FedAvg, 30 rounds, 1 local epoch | 84.3% | 81.8% |
| FedAvg, 5 local epochs | 84.2% | 81.6% |
| FedAvg, 5 local epochs, 25% of clients per round | 84.0% | 81.8% |
| FedAvg, then 5 epochs of fine-tuning on each client | 83.8% | 85.9% |

Three findings stand out.

**When the data are alike, federated matches centralized.** FedAvg reached 84.3% against 84.2% centralized, and training alone, with only 40 examples, scored 74.2%. Using only a quarter of the clients per round barely mattered.

**When the data differ, the shared model is a compromise.** It scored 81.6% to 81.8%, which is lower than clients training alone at 83.4%, since each client's own data show its own pattern and the shared model averages across patterns. Pooled training had the same problem at 82.0%. This isn't a flaw of federation. It is the aggregation bias of [Where Bias Comes From](/data-ai/bias-sources): one model for different groups.

**Personalizing recovers it.** Fine-tuning the shared model on each client's own data for a few steps gave 85.9%, the best result, because it combines what all clients share with what each one differs in.

Our linear model converged within a round or two, so rounds hardly matter here. Neural networks need many rounds, and non-identical data slow convergence further, which is why published results report rounds to a target accuracy.

## Is It Private

Not by itself. Keeping raw data on the device is a real gain, and the updates are still computed from the data.

- **Updates can leak.** The attacks of [Memorization and Privacy Attacks](/data-ai/privacy-attacks) apply to an update as they do to a model, and a server that sees individual updates may infer something about the client's data
- **Secure aggregation** lets the server see only the sum of many clients' updates, never one client's alone
- **Differential privacy** can be added by clipping and adding noise to updates, as in [Differential Privacy](/data-ai/differential-privacy), which gives a formal guarantee that doesn't depend on trusting the server
- **The final model can leak** too, since it is trained on all the clients' data

A complete design combines local training, secure aggregation and differential privacy, and each layer has a cost in accuracy, compute or complexity.

## Engineering Problems

| Problem | Why It Occurs |
| --- | --- |
| Non-identical data | Clients differ, so local updates pull in different directions |
| Unreliable clients | Phones drop out, so rounds use whoever is available, which may be a biased sample |
| Heterogeneous devices | Slow devices hold up a round or are skipped |
| Communication cost | Sending a large model each round is expensive on mobile data |
| Hard to debug | You can't look at the data, so errors are harder to analyze, as in [Error Analysis](/data-ai/error-analysis) |
| Poisoned updates | A malicious client can send harmful updates, as in [Data Poisoning and Supply Chain Risks](/data-ai/poisoning) |
| Evaluation | Held-out data also sits on clients, so measurement must be federated too |

## When It Fits

It fits when data can't or shouldn't leave its owner, such as text typed on phones or records held by hospitals, and when enough clients exist to learn something shared. If you can legally and safely collect the data, centralized training is simpler, as the equal numbers above suggest. For a model where phones also run the model, see [Models on Devices and at the Edge](/data-ai/edge-deployment).

## Key Points

- Federated learning trains on each client's data and sends back only model updates, which a server averages
- With similar data, FedAvg matched centralized training, 84.3% against 84.2% in our test
- When clients differ, one shared model was a compromise at 81.7%, and fine-tuning on each client reached 85.9%
- <u>Keeping data on the device is not a privacy guarantee, since updates can leak, so add secure aggregation and differential privacy</u>
- Expect non-identical data, unreliable clients and poisoning risks
