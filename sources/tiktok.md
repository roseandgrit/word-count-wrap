# TikTok DMs

TikTok has no API for DMs. Use the export.

1. TikTok app > Profile > menu > Settings and privacy > Account > Download your data. Choose **JSON** and "All data".
2. It takes up to a few days. Download it from the same screen and unzip into `./my-data/tiktok/`.
3. Open `user_data_tiktok.json` (the name can vary). Look under `Direct Message` > `Direct Messages` > `ChatHistory`. Each chat key names the other person ("Chat History with username:"), and each message has `Date`, `From` and `Content`.
4. Content that is only a shared video link counts as zero words.
