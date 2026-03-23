### List of bugs

- `Offline` -> `Not Ready`:
    - On the home page (prior to accepting a chat), transitioning the `Agent Status` from `Offline` to `Not Ready` causes the `Chat Invite Card` to appear.
    - When `Offline` or `Not Ready`, the expected behaviour is for the `Waiting Card` to appear (and not the `Chat Invite Card`) as the agent is not prepared to accept a new chat.

- Message count badge:
    - As stated in the assignment example, the message count badge does not increase past **35 messages**, even if more messages are sent.
    - The expected behaviour is for the message count to continue to increase.

### Other issues

- Truncated descriptions:
    - Descriptions for `Recent Transcriptions` and `Account History` are truncated to 60 characters.
    - In terms of UX, this is perhaps not ideal, but for the purposes of this assignment, I have made the _assumption_ that this is a simplification.
    - I have modified my tests to consider such truncations as valid. 

Back to [README.md](README.md).