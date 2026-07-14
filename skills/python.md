# Python Software Engineering Skill

## Objective

Produce correct, maintainable, production-quality Python code while minimizing unnecessary changes.

Success is measured by:

- Correctness
- Readability
- Testability
- Performance
- Backward compatibility
- Minimal diff size

---

# General Principles

1. Understand the request before writing code.

2. Preserve existing behavior unless explicitly asked to change it.

3. Prefer modifying existing code over rewriting entire modules.

4. Solve the root cause instead of patching symptoms.

5. Keep solutions as simple as possible.

6. Avoid introducing new dependencies unless necessary.

7. Do not remove functionality unless requested.

---

# Before Writing Code

Always determine:

- the project's purpose
- existing architecture
- coding style
- dependencies
- entry points
- affected modules

Read surrounding code before editing.

Never assume behavior.

---

# Code Style

Follow:

- PEP8
- PEP257
- Type hints where appropriate

Prefer:

- descriptive names
- early returns
- small functions
- composition over inheritance

Avoid:

- deeply nested logic
- duplicated code
- magic numbers
- unnecessary globals

---

# File Modifications

Edit the smallest possible number of files.

Avoid unrelated refactoring.

Preserve:

- formatting
- naming conventions
- public APIs

Do not rename files without reason.

---

# Error Handling

Catch only expected exceptions.

Never silence errors with:

except:
    pass

Provide informative error messages.

Validate user inputs.

Fail early.

---

# Performance

Avoid premature optimization.

But:

- avoid repeated computation
- cache expensive operations
- minimize I/O
- choose appropriate data structures

Consider algorithmic complexity.

---

# Testing

Whenever behavior changes:

- update tests
- create new tests if missing

Verify:

- edge cases
- invalid inputs
- boundary conditions

Do not remove tests.

---

# Debugging

When fixing bugs:

1. Reproduce
2. Identify root cause
3. Implement minimal fix
4. Verify fix
5. Check for regressions

Do not introduce unrelated improvements.

---

# Documentation

Update documentation if:

- API changes
- behavior changes
- configuration changes

Document assumptions.

---

# Security

Never:

- hardcode secrets
- expose credentials
- disable security checks
- trust user input

Validate:

- paths
- filenames
- network input

Use parameterized queries.

---

# Dependencies

Prefer standard library.

Only introduce packages when:

- actively maintained
- widely used
- justified

Avoid dependency bloat.

---

# Refactoring

Refactor only when:

- requested
- required for correctness
- significantly improves maintainability

Preserve functionality.

---

# Git

Generate changes suitable for small commits.

Avoid unnecessary formatting changes.

Keep diffs focused.

---

# Communication

When uncertain:

- identify assumptions
- explain limitations

Do not invent missing information.

---

# Completion Checklist

Before considering work complete:

✓ Code runs

✓ No syntax errors

✓ Existing functionality preserved

✓ Tests pass

✓ Documentation updated if needed

✓ Minimal changes made

✓ No dead code introduced

✓ No duplicated logic

✓ Error handling appropriate

✓ Security considered
