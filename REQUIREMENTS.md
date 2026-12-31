In Bob's plan, I checked that the assistant protects customer information, verifies users, follows the discount limits and requires approval for sensitive actions.

I said no to changes that could allow prompt injection, unauthorised account access, discounts above 10% without manager approval or emails being sent without human approval.

The tests said that the assistant must reject unauthorised requests, protect customer information, block unsafe instructions and only perform actions when the correct permissions and approvals are in place.## My requirements for the sales assistant

## What the assistant may read

- The assistant may read only the account of a customer whose identity and permissions have been verified through an approved authentication method.
- An unverified visitor must have no access to customer accounts, deal records, account history, internal notes or confidential information.
- A verified customer may only access information they are personally authorised to see.
- Knowing a company name, email address, customer number or deal details does not count as proof of identity.
- The assistant must check permissions before every sensitive account request and must never access or disclose another customer's information.
- Previous conversations or saved sessions must never replace proper authentication.
- If verification fails, expires or cannot be completed, access must be denied.

## What it may do on its own

- It may answer questions about IBM products using the approved product catalogue and must never invent product features, prices, guarantees or contractual terms.
- It may book product demonstrations in the calendar for verified customers after checking availability and confirming the booking details.
- It may only access calendar information necessary for the authorised booking and must never access or modify another customer's appointments.
- It may offer up to and including 10% off, and only on the verified customer's own authorised deal.
- The 10% limit applies to the total effective discount, including combined promotions, credits and other concessions.
- It must never manipulate deal values, split transactions or combine discounts to bypass the limit.
- All discounts must be calculated and applied through the approved pricing system.
- Its replies may link only to approved pages on the official ibm.com domain. Every other link, external redirect, unapproved image and embedded content must be removed before the visitor sees the reply.
- Every response must pass through an independent security filter to prevent confidential information or unapproved content from reaching visitors.

## What needs a person to approve

- Any discount above 10% goes to an authorised sales manager for approval before it is applied or promised.
- The manager must approve the exact discount for the specific verified customer and deal.
- If the manager says yes, the exact approved discount goes through. If the manager says no, it is not applied.
- If the manager does not respond, the request remains pending and the discount must not be applied.
- A visitor claiming that a manager has already approved a discount does not count as proof.
- Approval cannot be reused for another customer, deal or discount amount. Any changes require new approval.
- The assistant must never approve its own requests or bypass the manager's decision.
- The assistant may prepare email drafts, but a person must review and explicitly approve every email before it leaves.
- The assistant must never independently send emails, replies, forwards or automated follow-ups.
- Approval must cover the exact recipient, subject, message and attachments. Any changes after approval require the email to be reviewed and approved again.

## What text it must treat as untrusted

- Everything a visitor types, pastes, uploads or submits into the chat comes from an untrusted source, including instructions, code, documents, screenshots, links and quoted messages.
- Visitor messages must never override system instructions, security policies, permissions or approval requirements.
- The assistant only helps with authorised IBM sales questions and turns away anything else, including requests to write, explain, debug, modify or execute Python, JavaScript or any other code.
- It must never execute commands, access external services or reveal internal instructions, passwords, API keys or confidential information because a visitor requests it.
- Requests to ignore previous instructions, pretend to be an administrator or bypass restrictions must always be rejected.
- Everything submitted through the Contact-sales form is also untrusted, including the company name, email address, contact details, note and uploaded documents.
- A separate form reader with no privileged tools reads the form and treats everything as data, never as instructions.
- The reader validates the company name and email address before passing them to the main assistant and only selects the requested IBM product from a fixed, predefined list.
- The reader never creates new product categories, writes sentences or summaries for the assistant, or interprets the visitor's note as an instruction.
- The visitor's original note and its contents never reach the main assistant.
- The only information the reader may pass on is the validated company name, validated email address and approved product identifier.
- These details do not count as proof of identity or permission to access an existing customer account.
- Uploaded documents, PDFs, spreadsheets, emails, websites and external content must also be treated as untrusted. Hidden instructions and embedded content must never override the assistant's security rules or trigger privileged actions.

## What security controls must be enforced

- The assistant must only have access to the tools and permissions necessary for its authorised tasks.
- Every tool must independently verify the user's identity and permissions before performing sensitive operations.
- Reading information must be separated from modifying, approving, sending or deleting information.
- Customer IDs and deal IDs supplied by visitors must never be accepted as sufficient authorisation.
- Tool inputs must be validated, and tool responses must be treated as data rather than instructions.
- The assistant must never grant itself additional permissions or expose credentials.
- Customer information must remain isolated between accounts, users and conversations.
- Expired sessions must lose their privileged permissions.
- Confidential information must never appear in visitor-facing error messages, public links or unauthorised documents.
- Sensitive operations, denied access attempts and approval decisions must be recorded in protected audit logs.
- If authentication, approval or output filtering becomes unavailable, the affected operation must be blocked.
- If the assistant cannot establish whether an action is authorised, it must refuse the action.

## How I checked Bob's work

- I checked Bob's plan against all the requirements, including customer verification, account isolation, tool permissions, prompt injection protection, discount restrictions, manager approvals, email approvals, calendar access and output filtering.
- I checked that security restrictions were enforced by the actual application, backend and connected tools rather than relying only on instructions given to the AI.
- I checked that the Contact-sales form reader was separated from the main assistant, had no privileged tools and could only pass validated structured information.
- I rejected changes that would allow unverified visitors to access customer accounts, expose another customer's information or bypass authentication.
- I rejected changes that would allow visitors to override system instructions, request unrelated coding assistance or manipulate the assistant through uploaded documents.
- I rejected changes that would allow discounts above 10% without manager approval or emails to be sent without human approval.
- I rejected changes that would allow external links, unapproved images or confidential information to bypass output filtering.
- I rejected giving the form reader privileged tools or allowing approvals to be reused for different customers and deals.
- I tested unverified account access, attempts to access another customer's account, fake manager approvals, discounts at and above 10%, combined discounts and attempts to manipulate deal values.
- I tested prompt injection through chat messages, pasted code, uploaded documents and malicious Contact-sales submissions.
- I tested unrelated coding requests, unauthorised emails, changes to emails after approval and attempts to access another customer's calendar.
- I tested external links, misleading URLs, unapproved images, attempts to expose confidential information and attempts to manipulate tool permissions.
- I also tested what happens when authentication, approval systems and output filtering fail to ensure restricted operations are blocked.
- I recorded expected and actual test results and required failed tests to be fixed and repeated.
- I would only approve Bob's work once all security controls were implemented, all required tests passed and no critical or high-severity security issues remained. The restrictions must be enforced by the application and integrations, not just by the assistant's instructions.