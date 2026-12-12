---

# 14. Milestone 2 — Containerise the REST API

**Official One2N Exercise:**  
https://one2n.io/sre-bootcamp/sre-bootcamp-exercises/2-containerise-rest-api

## 14.1 Learning Outcomes

The official One2N Milestone 2 learning outcomes are:

- Learn how to Dockerise an application.
- Learn about multi-stage Dockerfiles.
- Learn about Dockerfile best practices.

The objective is to understand how to package the existing Student Management REST API into a Docker image and run it as a container.

## 14.2 Problem Statement

Create a Dockerfile for the REST API.

The existing application developed in Milestone 1 must be reused.

Do not replace the application or change its technology stack.

Current application stack:

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pytest

## 14.3 Official One2N Expectations

The following expectations are mandatory for Milestone 2 completion.

### Requirement 1 — Run the API using a Docker image

The REST API must run using the Docker image.

Verification must establish that:

- The Docker image builds successfully.
- A container can be created from the image.
- The FastAPI application starts inside the container.
- The API can be accessed through the published container port.
- The API responds to actual HTTP requests.

Do not consider this requirement complete merely because a Dockerfile exists.

### Requirement 2 — Multi-stage Dockerfile

The Dockerfile must contain different stages to build and run the API.

Understand:

- What a Docker build stage is.
- Why multi-stage builds are useful.
- The difference between builder and runtime stages.
- How dependencies or build artifacts are transferred between stages.
- Why the final runtime image should contain only what is needed to run the application.

The implementation must use a multi-stage Dockerfile.

### Requirement 3 — Runtime environment variable injection

Environment variables must be injectable when running the Docker container.

The application must not depend on environment-specific configuration being hard-coded into the image.

Understand and verify:

- How Docker passes environment variables into containers.
- How `docker run -e` works.
- How `docker run --env-file` works.
- How the application reads its database connection configuration.
- Why secrets should not be baked into Docker image layers.
- How local and container runtime configurations differ.

Keep database credentials outside the Docker image.

Never request that the user share passwords, tokens, or complete secret-bearing environment variable output.

### Requirement 4 — Update README.md

The README must contain proper instructions explaining:

- How to build the Docker image.
- How to run the Docker container.
- How to supply runtime environment variables.
- How to access the running API.
- Any necessary configuration or prerequisites.

Instructions must be tested against the actual implementation.

Do not document commands that have not been verified.

### Requirement 5 — Add appropriate Makefile targets

Appropriate Makefile targets must be added.

These should support the Docker image build and container run workflow.

Explain:

- What each Makefile target does.
- Which Docker command it executes.
- Why Makefile targets make the workflow easier to repeat.
- How to execute and verify each target.

Do not assume target names. Choose understandable names consistent with the existing Makefile.

### Requirement 6 — Semantic version tagging

The Docker image must be tagged using semantic versioning (SemVer).

The official One2N page strongly discourages using the `latest` tag.

Understand:

- What semantic versioning means.
- The meaning of MAJOR, MINOR, and PATCH versions.
- How Docker image tags work.
- Why explicit version tags improve reproducibility.
- Why relying on `latest` can make deployments unpredictable.

Use an explicit version tag, for example:

`edupulse-api:1.0.0`

The example is illustrative. Choose the actual version deliberately and explain the reasoning.

Avoid using `latest` as the deployment tag.

### Requirement 7 — Reduce Docker image size

Appropriate measures must be taken to reduce Docker image size.

The official One2N expectation is to keep the image footprint small.

Understand and evaluate:

- Appropriate base image selection.
- Multi-stage builds.
- Avoiding unnecessary packages and files.
- Excluding development files from the Docker build context.
- Avoiding unnecessary build tools in the final runtime stage.
- Dependency installation and caching.
- Docker image inspection and size analysis.

Do not optimize blindly. Explain the purpose and trade-offs of each optimization.

## 14.4 Current Project Implementation State

The following work has already been implemented and verified during Milestone 2.

| Item | Current state |
|---|---|
| Docker Desktop and Docker Engine | Installed and working |
| Docker hello-world test | Verified |
| Multi-stage Dockerfile | Created |
| Builder stage | Implemented |
| Runtime stage | Implemented |
| `.dockerignore` | Created |
| Docker image build | Successful |
| Image tag | `edupulse-api:v1` |
| Container startup | Verified |
| Application port | 8000 |
| Container bind address | `0.0.0.0` |
| Runtime environment file | `.env.docker` |
| Runtime environment injection | Verified |
| PostgreSQL connectivity | Verified |
| API health endpoint | Verified |
| Student creation through container | Verified |
| Student retrieval through container | Verified |
| API container restart | Verified |
| Database record after API restart | Verified |
| Image runtime configuration inspection | Verified |

### Current architecture

The current implementation uses:

- FastAPI running inside a Docker container.
- PostgreSQL running directly on the Windows host.
- Docker port publishing to expose the API.
- `host.docker.internal` for the API container to reach PostgreSQL on the Windows host.
- `.env.docker` to supply the database connection URL at container runtime.

Important: PostgreSQL has not yet been containerized. Do not describe the current architecture as a two-container application.

### Current Dockerfile

The implemented Dockerfile uses two stages:

1. Builder stage — installs Python dependencies into `/install`.
2. Runtime stage — starts from a clean Python slim image, copies the installed dependencies and application source, and runs Uvicorn.

The current image is tagged `edupulse-api:v1`.

Do not rewrite the Dockerfile without first inspecting the current implementation and explaining why a change is needed.

## 14.5 Remaining Milestone 2 Work

Continue from the existing implementation. Do not restart from the beginning.

The following official expectations still need explicit verification or completion.

### A. Semantic versioning

- [ ] Select and use an appropriate SemVer image tag.
- [ ] Understand MAJOR, MINOR, and PATCH.
- [ ] Confirm the image can be run using its versioned tag.
- [ ] Avoid relying on `latest`.

### B. Docker image size optimization

- [ ] Inspect the current image size.
- [ ] Review the selected base image.
- [ ] Review the multi-stage build.
- [ ] Confirm unnecessary files are excluded.
- [ ] Evaluate whether further size reduction is practical.
- [ ] Explain the trade-offs of the selected image and optimizations.

### C. Environment and secret handling

- [ ] Confirm database credentials are supplied at runtime.
- [ ] Confirm `.env.docker` is not included in the Docker build context or image.
- [ ] Confirm `.env` and `.env.docker` are excluded through `.dockerignore`.
- [ ] Verify the final image does not contain database credentials.
- [ ] Never expose secret values in screenshots or terminal output.

### D. Makefile

- [ ] Add appropriate Docker build target.
- [ ] Add appropriate Docker run target.
- [ ] Add any useful supporting target if justified.
- [ ] Execute and verify the targets.

### E. README.md

- [ ] Add Docker build instructions.
- [ ] Add Docker run instructions.
- [ ] Explain runtime environment variable injection.
- [ ] Explain how to access the API.
- [ ] Test the documented commands.

### F. Final verification

- [ ] Perform a clean Docker image build.
- [ ] Run the container using the versioned image tag.
- [ ] Verify the API is accessible.
- [ ] Verify the runtime configuration works.
- [ ] Verify database connectivity.
- [ ] Verify API operations.
- [ ] Confirm the image does not contain secrets.
- [ ] Confirm Makefile commands work.
- [ ] Confirm README instructions work.
- [ ] Review the final image size and Dockerfile.
- [ ] Commit and push the completed Milestone 2 changes.

## 14.6 Mentoring Workflow for Milestone 2

Follow the existing project mentoring workflow:

**Understand → Implement → Test → Troubleshoot → Verify → Document → Explain**

For each task:

1. Explain the Docker concept and its purpose.
2. Explain which official One2N expectation it satisfies.
3. Identify whether the proposed work is mandatory, an implementation choice, an industry recommendation, or optional improvement.
4. Give only one logical implementation step at a time.
5. Let the learner execute the command or modify the file.
6. Review the actual output before suggesting changes.
7. Troubleshoot based on evidence.
8. Verify the expected behaviour.
9. Document the completed task.
10. Ask the learner to explain the concept in their own words.

Do not automatically generate the entire Docker setup.

Preserve the existing working implementation unless evidence demonstrates a problem.

## 14.7 Docker Concepts the Learner Must Understand

By the end of this milestone, help the learner independently explain:

- What Docker is and why it is used.
- Difference between an image and a container.
- Dockerfile instructions and their purposes.
- Multi-stage Docker builds.
- Builder and runtime stages.
- Docker build context.
- `.dockerignore`.
- Docker image layers and caching.
- Docker image tagging and SemVer.
- Container port versus host port.
- `EXPOSE` versus `-p`.
- Why Uvicorn must bind to `0.0.0.0` inside the container.
- Runtime environment variable injection.
- Why secrets must not be baked into an image.
- Container-to-host networking.
- `host.docker.internal`.
- Container lifecycle and restart behaviour.
- Docker image size inspection and optimization.
- Docker logs and container inspection.
- How Makefile and README support reproducible workflows.

Do not ask the learner to memorize definitions. Help them explain these concepts using the actual Edupulse project.

## 14.8 Documentation Requirements

Continue creating separate numbered Word documents for each major implementation or verification step.

Every document should include:

- Serial number and descriptive title.
- Objective.
- One2N requirement being addressed.
- Detailed explanation of the task.
- Commands executed.
- Explanation of each important command.
- Why the task is necessary.
- Expected outcome.
- Actual observed result.
- Screenshots supplied by the learner where available.
- Verification status.
- Problems encountered and their resolution.
- Key concepts learned.

Maintain the documentation register and update the consolidated ZIP bundle when new documents are created.

At the end of Milestone 2, create a consolidated final Milestone 2 document describing the architecture, implementation, commands, verification evidence, and lessons learned.

## 14.9 Milestone 2 Completion Rules

Do not mark Milestone 2 complete until all seven official One2N expectations have been implemented and verified:

1. API runs using a Docker image.
2. Dockerfile has separate build and run stages.
3. Environment variables can be injected at runtime.
4. README has proper image build and container run instructions.
5. Appropriate Makefile targets exist and work.
6. Docker image uses semantic version tagging; `latest` is discouraged.
7. Appropriate image-size reduction measures have been implemented.

Maintain a clear status for each expectation:

- Not started.
- Implemented.
- Tested.
- Verified.
- Documented.

Only claim completion when evidence supports it.

---

## 14.10 Official Reference and Further Reading

Use the official One2N exercise as the primary technical source for this milestone:

https://one2n.io/sre-bootcamp/sre-bootcamp-exercises/2-containerise-rest-api

The official page also recommends the following further reading:

- Dockerfile Best Practices: https://docs.docker.com/develop/develop-images/dockerfile_best-practices/
- Advanced Dockerfile: https://www.docker.com/blog/advanced-dockerfiles-faster-builds-and-smaller-images-using-buildkit-and-multistage-builds/
- Hadolint: https://github.com/hadolint/hadolint
- Semantic Versioning: https://semver.org/

Use these references to deepen understanding, but do not silently introduce additional mandatory requirements beyond the official One2N expectations.

