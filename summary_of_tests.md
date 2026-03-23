### Summary of tests

- Effects of agent status transitions:
    - The effects of agent status transitions (ex. `Offline` -> `Ready`, `Ready` -> `Not Ready`, etc.) where tested prior to accepting a chat.
    - One bug was identified when transitioning from `Offline` -> `Ready`.
    - The following components were verified:
        - A `Waiting card` appears in the chat panel, if and only if, the status is `Offline` or `Not Ready` and the chat has not been accepted.
        - An `Invite card` appears in the chat panel, if and only if, the status is `Ready` and the chat has not been accepted.

- Effects of chat acceptance:
    - A `Locked card` appears in the workspace, if and only if, the chat has not been accepted.
    - The  `Interaction information panel`/`Customer profile` panel appears in the workspace, if and only if, the chat has been accepted.
    - The `Chat stream` appears in the chat panel, if and only if, the chat has been accepted.

- Workspace:
    - `Interaction Information` and `Account History` were accessed via the tab buttons to ensure that both were functional.
    - Tabs were switched multiple times along side agent status changes.
    - The badges (element counts) for `Recent Transactions` and `Account History` were verified.
    - `Recent Transactions` and `Account History` were occasionally paginated. `Previous` and `Next` buttons would appear, along with a page counter (this occurs when the list exceeds 10 and 5 elements, respectively).
    - In such a case, the content of each page was verified, first by iterating forward using the `Next` button, then by iterating backward using the `Previous` button. During this process, the page count was verfied as well. 

- Chat stream:
    - Initial chats of varying sizes from **1** - **250**, were tested, the badge count was checked for consistency. A bug was found at a size of **35**.
    - Sending chats was also tested, up to **25** sent messages.
    - Chat message submission was tested with both the `ENTER` key and the `Send` button.
    - The send button was verified to only be enabled when the textbox contained text (and not only whitespace).

- Authenticated users:
    - Interaction information and customer profiles were tested for all user accounts from `10001` to `10050`.

- Unauthenticated users:
    - To ensure that customer data did not get inadvertently exposed for an unauthenticated customer, unauthenticated chats were intiated with both valid and invalid customer account numbers.
    - It was verified that the `Customer Profile` tab was empty.
        
Back to [README.md](README.md).