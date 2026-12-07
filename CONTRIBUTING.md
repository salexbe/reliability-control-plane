# Contributing

Thank you for your interest in Reliability Control Plane.

The project is in its early design stage. Contributions should help keep the first milestone focused, understandable, testable, and secure.

## Before making changes

1. Read the [product requirements](docs/product-requirements.md).
2. Review the [architecture](docs/architecture.md).
3. Check existing issues and open pull requests to avoid duplicate work.
4. For substantial changes, open an issue to discuss the proposal before implementation.

## Development principles

- Keep changes small and focused.
- Prefer clear, maintainable code over clever abstractions.
- Add tests for new behaviour and bug fixes.
- Document API and behaviour changes.
- Make reliability calculations deterministic and explainable.
- Do not introduce a new infrastructure dependency without a concrete need.
- Do not include credentials, production data, or proprietary material.

## Suggested workflow

1. Create an issue describing the problem or improvement.
2. Create a branch from `main`.
3. Make the smallest complete change.
4. Run relevant tests and checks.
5. Open a pull request describing the change, design choices, and validation performed.

## Commit messages

Use clear, action-oriented messages. Examples:

- `docs: clarify error-budget calculation`
- `feat: add service registry endpoint`
- `test: cover zero-traffic SLI case`
- `fix: reject unknown service dependency`

## Reporting issues

Please include:
- What you expected to happen
- What actually happened
- Reproduction steps
- Relevant logs or sample input with secrets and personal data removed
- Environment and version details

## Code of conduct

Be respectful, constructive, and inclusive. Assume good intent and focus discussion on ideas, behaviour, and technical evidence.
