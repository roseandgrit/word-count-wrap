# Facebook Messenger

Most Messenger chats are end-to-end encrypted now, and the regular Facebook export leaves them out.

**Route A, the browser:** open `facebook.com/messages` with Claude in Chrome. Messenger may ask for the user's chat PIN to restore encrypted history. **The user types the PIN.** Each message row has an `aria-label` like "Message sent March 4, 2026, 9:15 PM by Name: text". Normalize narrow spaces (U+202F) before parsing. The list is virtualized, so collect while scrolling up and de-duplicate.

**Route B, the export:** Messenger > Settings > Privacy & safety > End-to-end encrypted chats > Message storage > Download secure storage data. Format JSON. Parse it like the Instagram export.

**Save the text on this pass.** Every row gets the message's `text` along with its count, so the card lines in Step 6 never need a second trip through Messenger.
