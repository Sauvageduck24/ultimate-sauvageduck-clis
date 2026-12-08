# Moodle Agent CLI

`moodle-agent run courses`, `moodle-agent run assignments`, and other allowlisted operations forward to the separately installed `uma` executable from [CLI-CV-UMA](../uma). Output is JSON. Install the upstream package first. Authentication remains manual through `uma login`, which stores a local persistent session using the upstream platform-specific protection. Only documented read-only query commands are forwarded; no assignment or forum writing command is allowed.
