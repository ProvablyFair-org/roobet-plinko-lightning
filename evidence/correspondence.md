# Where could a player see the rate before betting?

The player gave us permission to share the correspondence. We’ve included excerpts from the messages, with spacing and line breaks normalised. The email images here are unmarked screenshot crops. Our X graphics use the same message text rendered at higher resolution, with highlights added. We kept the original files, account details, bet records and support chats private.

## 9 November 2026 · Roobet Risk Team

> The advertised 99% RTP relates to Plinko’s standard mode, whereas Lightning mode, the mode you played operates at 96% RTP. Selecting Lightning changes the payout structure and applicable RTP; the 99% figure therefore does not describe the returns applicable to your Lightning wagers. That being said, we are in no position to grant your compensation request.

Roobet then addressed the separate complaint about how Lightning bets counted towards promotional rewards. The email says the player declined an earlier $1,100 bonus. Roobet increased the offer.

> Following further consideration, we would like to offer an increased $2,000 bonus with a 10× qualified wagering requirement to resolve the promotional rewards portion of your complaint.

> Please let us know whether you would like to accept this offer before crediting it.

![The same email shows the RTP decision, the increased bonus offer and the request to confirm acceptance](reply-09-nov.png)

The screenshot above shows the two parts of the reply together. This email does not establish that the player accepted or received the bonus. The [November VIP terms](november-promotion.md) are a separate example of how Roobet described Lightning. We have no basis to tie that particular promotion to this offer.

## 9 November 2026 · The player

> I therefore ask you directly: point to where, prior to my play, Roobet disclosed that Lightning mode operates at a different RTP than the advertised 99%, in the game interface, the game page, the guide, the FAQ, or any terms. If such a disclosure exists, cite it precisely.

The player attached the [FAQ](faq.png), [mode descriptions](modes.png) and [volatility guidance](volatility.png).

## 13 November 2026 · Roobet Risk Team

The signed Date header records 14:49:14 UTC. [Compare the guide’s publication time](live-data.md#comparing-the-timestamps).

> We’ve received your email and are reviewing the revised points you raised. We’ll be in touch once our review is complete.

![Cropped follow-up from the Risk Team saying it would be in touch after review](reply-13-nov.png)

Neither of Roobet’s emails identifies where the player could see Lightning’s 96% RTP before betting. The emails do not establish that Roobet promised 99% specifically for Lightning or that no other notice existed.

## Support conversation

We reviewed two overlapping screenshots of a support conversation about how Lightning bets counted towards promotional rewards. In the chat, support said it had reopened the compensation discussion internally.

The player told us this conversation took place after the 13 November email. The screenshots show no calendar date, so the sequence comes from the player. We have kept the screenshots private.

According to the player, their follow-ups with support only covered compensation for missed promotional rewards. They say support continues to ask them to wait while it reviews that issue. We have no evidence that Roobet reopened the request for compensation for the RTP difference.

## How we checked the messages

We checked both incoming emails privately using their original message files. Each contained signatures from `roobet.intercom-mail.com` and `mailgun.org`. The body hashes and signed header checks matched for all four signatures. We checked retrospectively after the signature validity windows had expired. The later reply references both earlier messages in its signed headers.

The [signature summary](email-checks.csv) reports our checks. It records the signed Date headers in UTC, not the time the player opened the emails. These checks support the origin and integrity of the two replies. They cannot establish that an assertion is true, authenticate the outgoing message or date the screenshots. Readers cannot repeat the signature checks from these excerpts alone.

We compared the earlier FAQ, mode and volatility screenshots with the player’s email attachments before publication. The originals matched byte for byte. We changed the filenames and removed embedded device information without changing the pixels. The repository checksums cover the published copies.

[Guide comparison](wording.md) · [Back to the evidence](../README.md)
