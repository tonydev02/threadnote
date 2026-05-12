# Conventional Commits 1.0.0

## Summary

The Conventional Commits specification is a lightweight convention on top of commit messages. It provides a simple rule set for creating an explicit commit history, which makes it easier to build automated tooling on top of commits.

This convention works well with SemVer because it describes features, fixes, and breaking changes directly in commit messages.

## Message Structure

Commit messages should be structured as follows:

```text
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

## Structural Elements

- `fix`: patches a bug in the codebase. This correlates with `PATCH` in Semantic Versioning.
- `feat`: introduces a new feature to the codebase. This correlates with `MINOR` in Semantic Versioning.
- `BREAKING CHANGE`: a footer beginning with `BREAKING CHANGE:` introduces a breaking API change. This correlates with `MAJOR` in Semantic Versioning.
- `!`: appending `!` after the type or scope also marks a breaking API change.
- Other types are allowed, such as `build`, `chore`, `ci`, `docs`, `style`, `refactor`, `perf`, and `test`.
- Footers other than `BREAKING CHANGE` may be provided and should follow a convention similar to git trailer format.
- A scope may provide contextual information and is contained in parentheses, such as `feat(parser): add ability to parse arrays`.

## Examples

### Description and Breaking Change Footer

```text
feat: allow provided config object to extend other configs

BREAKING CHANGE: `extends` key in config file is now used for extending other config files
```

### Breaking Change with `!`

```text
feat!: send an email to the customer when a product is shipped
```

### Scope and Breaking Change with `!`

```text
feat(api)!: send an email to the customer when a product is shipped
```

### `!` and Breaking Change Footer

```text
feat!: drop support for Node 6

BREAKING CHANGE: use JavaScript features not available in Node 6.
```

### No Body

```text
docs: correct spelling of CHANGELOG
```

### Scope

```text
feat(lang): add Polish language
```

### Multi-Paragraph Body and Multiple Footers

```text
fix: prevent racing of requests

Introduce a request id and a reference to latest request. Dismiss
incoming responses other than from latest request.

Remove timeouts which were used to mitigate the racing issue but are
obsolete now.

Reviewed-by: Z
Refs: #123
```

## Specification

The key words `MUST`, `MUST NOT`, `REQUIRED`, `SHALL`, `SHALL NOT`, `SHOULD`, `SHOULD NOT`, `RECOMMENDED`, `MAY`, and `OPTIONAL` are to be interpreted as described in RFC 2119.

- Commits MUST be prefixed with a type, followed by an optional scope, optional `!`, and required terminal colon and space.
- The type `feat` MUST be used when a commit adds a new feature.
- The type `fix` MUST be used when a commit represents a bug fix.
- A scope MAY be provided after a type.
- A scope MUST consist of a noun describing a section of the codebase surrounded by parentheses, for example `fix(parser):`.
- A description MUST immediately follow the colon and space after the type or scope prefix.
- A longer commit body MAY be provided after the short description.
- The body MUST begin one blank line after the description.
- A commit body is free-form and MAY consist of any number of newline-separated paragraphs.
- One or more footers MAY be provided one blank line after the body.
- Each footer MUST consist of a word token followed by either `: ` or ` #`, followed by a string value.
- A footer token MUST use `-` in place of whitespace characters, for example `Acked-by`.
- `BREAKING CHANGE` is an exception and MAY also be used as a footer token.
- A footer value MAY contain spaces and newlines.
- Footer parsing MUST terminate when the next valid footer token/separator pair is observed.
- Breaking changes MUST be indicated in the type/scope prefix or as an entry in the footer.
- If included as a footer, a breaking change MUST use uppercase `BREAKING CHANGE`, followed by a colon, space, and description.
- If included in the type/scope prefix, breaking changes MUST be indicated by `!` immediately before `:`.
- If `!` is used, `BREAKING CHANGE:` MAY be omitted from the footer section, and the commit description SHALL describe the breaking change.
- Types other than `feat` and `fix` MAY be used, for example `docs: update ref docs`.
- Conventional Commit units of information MUST NOT be treated as case-sensitive by implementors, except for `BREAKING CHANGE`, which MUST be uppercase.
- `BREAKING-CHANGE` MUST be synonymous with `BREAKING CHANGE` when used as a footer token.

## Why Use Conventional Commits

- Automatically generating changelogs.
- Automatically determining a semantic version bump.
- Communicating the nature of changes to teammates, users, and stakeholders.
- Triggering build and publish processes.
- Making it easier for people to contribute by giving them a structured commit history.

## FAQ

### How should I deal with commit messages in the initial development phase?

Proceed as if the product has already been released. Somebody is likely using or reviewing the software, and they will want to know what was fixed, what changed, and what breaks.

### Are the types in the commit title uppercase or lowercase?

Any casing may be used, but consistency is best. Prefer lowercase in this project.

### What if a commit conforms to more than one type?

Make multiple commits whenever possible. Conventional Commits works best when commits are organized by intent.

### Does this discourage rapid development?

It discourages moving quickly in a disorganized way. It helps teams move quickly over the long term.

### Does Conventional Commits limit commit types?

No. It encourages clear types such as `feat` and `fix`, while allowing teams to define additional types over time.

### How does this relate to SemVer?

- `fix` commits translate to `PATCH` releases.
- `feat` commits translate to `MINOR` releases.
- Commits with `BREAKING CHANGE` or `!` translate to `MAJOR` releases.

### How should I version extensions to Conventional Commits?

Use SemVer for extensions to this specification.

### What if I accidentally use the wrong commit type?

If the commit has not been merged or released, edit the history with an interactive rebase. After release, cleanup depends on the tools and process in use.

If the type is not part of the intended convention, such as `feet` instead of `feat`, tools based on Conventional Commits may miss that commit.

### Do all contributors need to use Conventional Commits?

No. In squash-based workflows, maintainers can clean up commit messages when merging.

### How does Conventional Commits handle revert commits?

Conventional Commits does not define explicit revert behavior. A recommended pattern is to use the `revert` type and a footer referencing reverted commit SHAs:

```text
revert: let us never again speak of the noodle incident

Refs: 676104e, a215868
```
