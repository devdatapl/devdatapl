### Software Engineer · Cyber Security Engineer · Data Engineering · DevOps · Data Platform

I build and secure data pipelines, AI applications and the platforms they run on.

<a href="#twenty-three-questions"><img src="assets/plates.svg" width="100%" alt="Exploded drawing of 23 repositories as blocks on four plates. From top to bottom: AI and full-stack, data, security, platform. The same repositories are listed below."></a>

## Six to start with

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/einvoice-lens"><img src="assets/einvoice.jpg" alt="Invoice with highlighted mistakes and a list of findings"></a>
<b><a href="https://github.com/devdatapl/einvoice-lens">einvoice-lens</a></b><br>
Opens German e-invoices in the browser, recalculates every amount and explains what is wrong.<br>
<sub>TypeScript, React, Vite</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/docintel"><img src="assets/docintel.jpg" alt="Chat answer with numbered sources next to the cited passage"></a>
<b><a href="https://github.com/devdatapl/docintel">docintel</a></b><br>
Ask questions about company documents and check every answer against its source.<br>
<sub>Python, FastAPI, pgvector, Next.js</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/orbit"><img src="assets/orbit.jpg" alt="Project board with tasks in four columns"></a>
<b><a href="https://github.com/devdatapl/orbit">orbit</a></b><br>
Project management for many organizations at once, with strict tenant separation and a full audit log.<br>
<sub>TypeScript, NestJS, PostgreSQL, Next.js</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/energy-data-lakehouse"><img src="assets/energy.jpg" alt="Dashboard with electricity generation by source and load"></a>
<b><a href="https://github.com/devdatapl/energy-data-lakehouse">energy-data-lakehouse</a></b><br>
German electricity market data, from raw files to a tested price forecast. The picture shows sample data.<br>
<sub>Python, dbt, DuckDB, Dagster</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/experiment-platform"><img src="assets/experiment.jpg" alt="Charts of false positives, statistical power and lost users in simulated experiments"></a>
<b><a href="https://github.com/devdatapl/experiment-platform">experiment-platform</a></b><br>
Looking at an A/B test 20 times raises false alarms from 5% to 25%. This service keeps them at 1.5%.<br>
<sub>Java 21, Kubernetes, Prometheus</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/devdatapl/eu-decoupling-study"><img src="assets/decoupling.jpg" alt="Line chart: EU GDP rises to 195 while CO2 falls to 82 with imports and 70 without"></a>
<b><a href="https://github.com/devdatapl/eu-decoupling-study">eu-decoupling-study</a></b><br>
Has the EU economy grown without more CO₂? A study that anyone can recompute, with real data.<br>
<sub>Python, pandas, SciPy</sub>
</td>
</tr>
</table>

## Twenty-three questions

Every repository answers one. Click for the answer.

### For people at work

<details>
<summary>Where in our documents does it say that? &nbsp;<sub>docintel</sub></summary>

> Every answer in the chat names the document and the page it came from. If no passage fits the question, the model is not even asked. People only see their own documents. [Open docintel](https://github.com/devdatapl/docintel)

</details>
<details>
<summary>Who changed this task, and what did it say before? &nbsp;<sub>orbit</sub></summary>

> Each change is saved together with the person and the changed fields, in the same transaction as the change itself. The end-to-end tests run against a real PostgreSQL. [Open orbit](https://github.com/devdatapl/orbit)

</details>
<details>
<summary>Is this invoice even correct? &nbsp;<sub>einvoice-lens</sub></summary>

> It recalculates the lines, the VAT and the totals of a German e-invoice and shows the sum next to each mistake. The file never leaves the browser. [Open einvoice-lens](https://github.com/devdatapl/einvoice-lens)

</details>
<details>
<summary>What if the AI reviewer comments on a line that does not exist? &nbsp;<sub>pr-sentinel</sub></summary>

> The comment is dropped and counted. Every finding has to match a line that the pull request really adds. Twelve fixed security rules run next to it, without any model. [Open pr-sentinel](https://github.com/devdatapl/pr-sentinel)

</details>
<details>
<summary>What if the attacker writes instructions for the AI? &nbsp;<sub>alert-triage-agent</sub></summary>

> Web addresses and browser names in an alert come from the attacker, so the agent handles them as data. An incident that tries to talk to the AI cannot be closed automatically. The agent can only read, and a person approves every action. [Open alert-triage-agent](https://github.com/devdatapl/alert-triage-agent)

</details>
<details>
<summary>Which team used up all the tokens? &nbsp;<sub>llmops-inference-gateway</sub></summary>

> The gateway counts tokens and estimated cost per team and sets a limit per minute. If a model server fails, it tries again and then switches to another one. [Open llmops-inference-gateway](https://github.com/devdatapl/llmops-inference-gateway)

</details>

### In the data

<details>
<summary>What makes electricity expensive in Germany? &nbsp;<sub>energy-data-lakehouse</sub></summary>

> The pipeline sets the price against the demand that wind and sun do not cover. Raw files are checked, modelled in dbt and compared with two simple guesses. The demo uses generated data, <code>make live</code> fetches the real figures. [Open energy-data-lakehouse](https://github.com/devdatapl/energy-data-lakehouse)

</details>
<details>
<summary>What happens if you look at an A/B test every day? &nbsp;<sub>experiment-platform</sub></summary>

> You find winners that do not exist. Where there is no difference at all, an ordinary t-test checked 20 times still reports one in 25% of cases. The sequential test used here stays at 1.5%. If users go missing on one side, the service refuses to answer. [Open experiment-platform](https://github.com/devdatapl/experiment-platform)

</details>
<details>
<summary>Can an economy grow while its emissions fall? &nbsp;<sub>eu-decoupling-study</sub></summary>

> In the EU it did. From 1990 to 2022 GDP grew by 95% and CO₂ fell by 18%, with imports counted. The report also says how uncertain these numbers are. [Open eu-decoupling-study](https://github.com/devdatapl/eu-decoupling-study)

</details>
<details>
<summary>What is left after the power fails in the middle of a write? &nbsp;<sub>emberkv</sub></summary>

> Everything that was confirmed. The tests simulate about 20,900 power failures, at every single disk operation, and no confirmed write was lost. [Open emberkv](https://github.com/devdatapl/emberkv)

</details>

### Against attackers

<details>
<summary>What does an attack look like on the wire? &nbsp;<sub>netguard</sub></summary>

> Its demo capture hides seven attacks between ordinary packets, among them a port scan and Log4Shell. netguard finds all seven. The packet decoder is written by hand and fuzzed on every push. [Open netguard](https://github.com/devdatapl/netguard)

</details>
<details>
<summary>The password was deleted. Is it gone? &nbsp;<sub>leakscan</sub></summary>

> No, it is still in the git history. leakscan finds it there and names the commit that added it. The report never shows the secret itself. [Open leakscan](https://github.com/devdatapl/leakscan)

</details>
<details>
<summary>Is this Bitcoin payment valid? &nbsp;<sub>satcheck</sub></summary>

> Most programs ask a library. satcheck works it out itself, from the hash to the signature. It agrees with every Bitcoin Core test case it was given. [Open satcheck](https://github.com/devdatapl/satcheck)

</details>
<details>
<summary>Would anyone notice the break-in? &nbsp;<sub>detection-as-code</sub></summary>

> A simulated attack moves from a build server into the AWS account. It should raise 15 alerts, and it raises exactly those 15. [Open detection-as-code](https://github.com/devdatapl/detection-as-code)

</details>
<details>
<summary>Why does this pipeline still have a password? &nbsp;<sub>workload-identity-zero-secrets</sub></summary>

> It does not need one. Pipelines and pods on Azure get tokens that expire after about an hour. A small tool lists the accounts that still use old secrets and those nobody owns. [Open workload-identity-zero-secrets](https://github.com/devdatapl/workload-identity-zero-secrets)

</details>
<details>
<summary>How do we know this container is ours? &nbsp;<sub>secure-gitops-platform</sub></summary>

> By its signature. The pipeline signs every image, and the cluster policy only admits images that this pipeline has signed. [Open secure-gitops-platform](https://github.com/devdatapl/secure-gitops-platform)

</details>

### Underneath

<details>
<summary>What has to happen before code may ship? &nbsp;<sub>cloud-native-service-cicd</sub></summary>

> The tests pass, no secret turns up in the history and the finished image is scanned. All of that comes before the upload. Then the image is signed and gets a list of its parts. [Open cloud-native-service-cicd](https://github.com/devdatapl/cloud-native-service-cicd)

</details>
<details>
<summary>Who is allowed to change production? &nbsp;<sub>gitops-kubernetes-platform</sub></summary>

> Nobody directly. A change goes through a reviewed pull request, and Argo CD brings the cluster in line with Git. The image that was tested in dev is, byte for byte, the one that runs in production. [Open gitops-kubernetes-platform](https://github.com/devdatapl/gitops-kubernetes-platform)

</details>
<details>
<summary>Can I try this change before it is merged? &nbsp;<sub>preview-operator</sub></summary>

> Yes. The operator gives every pull request its own sealed-off environment with a web address and deletes it when the time is up. [Open preview-operator](https://github.com/devdatapl/preview-operator)

</details>
<details>
<summary>When should the phone ring at night? &nbsp;<sub>observability-otel-stack</sub></summary>

> At 10% errors it has to, at 0.2% it must stay quiet. Both are unit tests, so nobody can break an alert by accident. [Open observability-otel-stack](https://github.com/devdatapl/observability-otel-stack)

</details>
<details>
<summary>What if someone forgets a safety setting? &nbsp;<sub>azure-terraform-platform</sub></summary>

> Then there is no production. Terraform refuses the plan if the cluster is open to the internet or the key vault could be wiped. [Open azure-terraform-platform](https://github.com/devdatapl/azure-terraform-platform)

</details>
<details>
<summary>What happens if you run the setup twice? &nbsp;<sub>ansible-linux-provisioning</sub></summary>

> The second time, nothing. The test does it on Debian and Ubuntu and fails if the second run changes anything. The setup also stops before it could lock you out. [Open ansible-linux-provisioning](https://github.com/devdatapl/ansible-linux-provisioning)

</details>
<details>
<summary>How would you destroy the evidence in this cloud? &nbsp;<sub>aws-landing-zone</sub></summary>

> With great difficulty. The logs of all accounts go to a separate archive and stay locked there for 400 days, and member accounts may not switch logging off. All rules are tested without an AWS account. [Open aws-landing-zone](https://github.com/devdatapl/aws-landing-zone)

</details>

## Follow one thing

**A commit** wakes up GitHub Actions. The tests run, Trivy scans the Docker image and cosign signs it. Argo CD and Helm bring it to Kubernetes, where Kyverno turns away what is not signed. The clouds underneath, Azure and AWS, are written in Terraform, the Linux servers in Ansible. Workload identity takes the place of stored passwords.

**A row of data** arrives as Parquet. dbt models and tests it in DuckDB while Dagster keeps the steps in order. In the web applications it lives in PostgreSQL, behind SQLAlchemy or Drizzle.

**A question** becomes an embedding. pgvector looks for passages that LlamaIndex has cut from the documents, and a model, reached through the OpenAI API, writes a structured answer from them. That is RAG. Labelled test cases show how good the models are.

**A click** lands in React or Next.js with Tailwind CSS. FastAPI, NestJS or Express answer it, documented in OpenAPI.

**An error** leaves a trace in OpenTelemetry, a number in Prometheus and a curve in Grafana.

Most of it is written in Python, TypeScript and SQL, with C++ where speed counts and Bash in between. Each repository explains why it is built the way it is.
