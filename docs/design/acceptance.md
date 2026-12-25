# Manual acceptance scenarios

Use a disposable project and a reviewed local checkout. Record the host, version, chosen modules and observed file changes.

1. With persistence off, ask for a review of one module. Expect file references, no writes and no external calls. Repeat with discover-and-extract. Expect project candidates only.
2. Offer a confirmed field retirement rule already covered by PROTO-001. Expect the existing match and no publication. Try a private service name and expect removal.
3. With a local graph and remote HTTP profile configured, request callers of a private symbol. Verify the remote service receives no query. Disable the graph and expect local evidence.
4. Ask a host without file access to initialize. Expect a portable diff or file proposal and explicit limitations. Test each host separately.
5. Check multiple equal-priority rules that disagree in prose. Require a human decision even when catalog metadata cannot detect the disagreement.

These scenarios require a host or a human reviewer. The offline suite exercises the CLI and policy functions only.
