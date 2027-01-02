<a href="https://sailorpepe.github.io/lightning-bugs/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sailorpepe/sailorpepe/main/assets/banner-phone.svg"><img src="assets/banner.svg" width="100%" alt="SAILORPEPE. Free AI, real bugs. Two green characters look out from behind the name while lightning strikes it."></picture></a>

I run **free AI on my own computer** to find real bugs in code people trust with their money, and I show people how to do it too. Twelve of my fixes were [merged into Litecoin](https://github.com/litecoin-project/litecoin/pulls?q=is%3Apr+is%3Amerged+author%3Asailorpepe) in 2026.

I also make iPhone apps: **[Ledger](https://sailorpepe.github.io/ledger-work-log/)**, a work log for anyone paid by the hour, and **[Midnight Loop](https://sailorpepe.github.io/midnight-loop/)**, Chicago's trains as lights. And there's **The Undesirables**: 4,444 AI characters, a crime game and a price service for trading cards.

**[Everything I built is on one page](https://sailorpepe.github.io/)**, like a character select screen. Tap it:

<a href="https://sailorpepe.github.io/"><picture><source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/sailorpepe/sailorpepe/main/assets/everything-phone.svg"><img src="assets/everything.svg" width="100%" alt="Everything I built: Midnight Loop, Ledger, Umbric, Lightning Bugs, Mushroom Oracle, The Undesirables, The Syndicate, Vessel and TCG Oracle."></picture></a>

## ⚡ Can you spot the bug?

**Round 1 of 3.** One of these two is a mistake that costs real money. Tap it.

<details name="round1">
<summary><picture><img align="middle" src="assets/round1-a.svg" width="94%" alt="A: MAIL_PASSWORD = os.environ[&quot;SHOP_MAIL_PASSWORD&quot;]"></picture></summary>

<picture><img src="assets/wrong.svg" width="100%" alt="Nope."></picture>

<p>A is fine. It asks the computer for the password, so it isn't in the code. In B the password is written right there for everyone to read.</p>

<p><b>Round 2 of 3.</b> Both of these guard a vault full of money. Which one has the bug?</p>

<details name="round2a">
<summary><picture><img align="middle" src="assets/round2-a.svg" width="94%" alt="A: function changeLimit(uint256 next) external onlyOwner { limit = next; }"></picture></summary>

<picture><img src="assets/wrong.svg" width="100%" alt="Nope."></picture>

<p>A is locked: <code>onlyOwner</code> lets only the owner in. B has no lock, so anyone could make themselves the owner.</p>

<p><b>Round 3 of 3, and this one is real.</b> It's from Litecoin's own code, shortened. A hint: Litecoin started in 2011.</p>

<details name="round3aa">
<summary><picture><img align="middle" src="assets/round3-a.svg" width="94%" alt="A: &quot;Copyright (C) %i-%i&quot;, 2009, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/right.svg" width="100%" alt="Right!"></picture>

<p>2009 is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-1.svg" width="100%" alt="You got 1 out of 3."></picture>

<p align="center"><b>One down. They hide well.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

<p align="center"><sub>⬆️ Your score · the card you skipped in round 3 ⬇️</sub></p>

</details>

<details name="round3aa">
<summary><picture><img align="middle" src="assets/round3-b.svg" width="94%" alt="B: &quot;Copyright (C) %i-%i&quot;, 2011, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/wrong.svg" width="100%" alt="Nope."></picture>

<p>2011 is right, that's when Litecoin started. 2009 in A is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-0.svg" width="100%" alt="You got 0 out of 3."></picture>

<p align="center"><b>They got you this time. Everybody starts here.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

</details>

<p align="center"><sub>⬆️ Round 3 · the card you skipped in round 2 ⬇️</sub></p>

</details>

<details name="round2a">
<summary><picture><img align="middle" src="assets/round2-b.svg" width="94%" alt="B: function changeOwner(address next) external { owner = next; }"></picture></summary>

<picture><img src="assets/right.svg" width="100%" alt="Right!"></picture>

<p>Nobody checks who is calling, so anyone could make themselves the owner. A has the word that's missing: <code>onlyOwner</code>.</p>

<p><b>Round 3 of 3, and this one is real.</b> It's from Litecoin's own code, shortened. A hint: Litecoin started in 2011.</p>

<details name="round3ab">
<summary><picture><img align="middle" src="assets/round3-a.svg" width="94%" alt="A: &quot;Copyright (C) %i-%i&quot;, 2009, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/right.svg" width="100%" alt="Right!"></picture>

<p>2009 is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-2.svg" width="100%" alt="You got 2 out of 3."></picture>

<p align="center"><b>Nice. One got away.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

<p align="center"><sub>⬆️ Your score · the card you skipped in round 3 ⬇️</sub></p>

</details>

<details name="round3ab">
<summary><picture><img align="middle" src="assets/round3-b.svg" width="94%" alt="B: &quot;Copyright (C) %i-%i&quot;, 2011, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/wrong.svg" width="100%" alt="Nope."></picture>

<p>2011 is right, that's when Litecoin started. 2009 in A is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-1.svg" width="100%" alt="You got 1 out of 3."></picture>

<p align="center"><b>One down. They hide well.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

</details>

</details>

<p align="center"><sub>⬆️ Round 2 · the card you skipped in round 1 ⬇️</sub></p>

</details>

<details name="round1">
<summary><picture><img align="middle" src="assets/round1-b.svg" width="94%" alt="B: PAY_PASSWORD = &quot;harbor-lantern-4471&quot;"></picture></summary>

<picture><img src="assets/right.svg" width="100%" alt="Right!"></picture>

<p>The password is written right in the code, so everyone who sees the code has it. A does it the safe way: it asks the computer for the password.</p>

<p><b>Round 2 of 3.</b> Both of these guard a vault full of money. Which one has the bug?</p>

<details name="round2b">
<summary><picture><img align="middle" src="assets/round2-a.svg" width="94%" alt="A: function changeLimit(uint256 next) external onlyOwner { limit = next; }"></picture></summary>

<picture><img src="assets/wrong.svg" width="100%" alt="Nope."></picture>

<p>A is locked: <code>onlyOwner</code> lets only the owner in. B has no lock, so anyone could make themselves the owner.</p>

<p><b>Round 3 of 3, and this one is real.</b> It's from Litecoin's own code, shortened. A hint: Litecoin started in 2011.</p>

<details name="round3ba">
<summary><picture><img align="middle" src="assets/round3-a.svg" width="94%" alt="A: &quot;Copyright (C) %i-%i&quot;, 2009, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/right.svg" width="100%" alt="Right!"></picture>

<p>2009 is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-2.svg" width="100%" alt="You got 2 out of 3."></picture>

<p align="center"><b>Nice. One got away.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

<p align="center"><sub>⬆️ Your score · the card you skipped in round 3 ⬇️</sub></p>

</details>

<details name="round3ba">
<summary><picture><img align="middle" src="assets/round3-b.svg" width="94%" alt="B: &quot;Copyright (C) %i-%i&quot;, 2011, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/wrong.svg" width="100%" alt="Nope."></picture>

<p>2011 is right, that's when Litecoin started. 2009 in A is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-1.svg" width="100%" alt="You got 1 out of 3."></picture>

<p align="center"><b>One down. They hide well.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

</details>

<p align="center"><sub>⬆️ Round 3 · the card you skipped in round 2 ⬇️</sub></p>

</details>

<details name="round2b">
<summary><picture><img align="middle" src="assets/round2-b.svg" width="94%" alt="B: function changeOwner(address next) external { owner = next; }"></picture></summary>

<picture><img src="assets/right.svg" width="100%" alt="Right!"></picture>

<p>Nobody checks who is calling, so anyone could make themselves the owner. A has the word that's missing: <code>onlyOwner</code>.</p>

<p><b>Round 3 of 3, and this one is real.</b> It's from Litecoin's own code, shortened. A hint: Litecoin started in 2011.</p>

<details name="round3bb">
<summary><picture><img align="middle" src="assets/round3-a.svg" width="94%" alt="A: &quot;Copyright (C) %i-%i&quot;, 2009, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/right.svg" width="100%" alt="Right!"></picture>

<p>2009 is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-3.svg" width="100%" alt="You got 3 out of 3."></picture>

<p align="center"><b>All three. You have the eye for this.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

<p align="center"><sub>⬆️ Your score · the card you skipped in round 3 ⬇️</sub></p>

</details>

<details name="round3bb">
<summary><picture><img align="middle" src="assets/round3-b.svg" width="94%" alt="B: &quot;Copyright (C) %i-%i&quot;, 2011, COPYRIGHT_YEAR"></picture></summary>

<picture><img src="assets/wrong.svg" width="100%" alt="Nope."></picture>

<p>2011 is right, that's when Litecoin started. 2009 in A is Bitcoin's first year, and it had slipped into Litecoin's copyright line. A free AI on my computer flagged it, we checked it and sent the fix, and <a href="https://github.com/litecoin-project/litecoin/pull/1190">Litecoin merged it</a> on December 14, 2026.</p>

<picture><img src="assets/score-2.svg" width="100%" alt="You got 2 out of 3."></picture>

<p align="center"><b>Nice. One got away.</b><br><a href="https://sailorpepe.github.io/lightning-bugs/start/">Put a free AI on your own computer</a> · <a href="https://sailorpepe.github.io/lightning-bugs/play/">Play the big round</a> · <a href="https://sailorpepe.github.io/lightning-bugs/locks/">Break a lock yourself</a><br><sub>To play again, reload the page.</sub></p>

</details>

</details>

</details>

## 🕹️ Tap one and look around

<p align="center">
<a href="https://sailorpepe.github.io/lightning-bugs/"><img src="assets/tile-bugs.svg" width="49%" alt="Lightning Bugs: free AI finds real bugs. See what it found and put one on your computer."></a>
<a href="https://sailorpepe.github.io/midnight-loop/"><img src="assets/tile-loop.svg" width="49%" alt="Midnight Loop: Chicago's trains, as lights. An iPhone app. Watch it, and play with the board."></a>
<a href="https://sailorpepe.github.io/ledger-work-log/"><img src="assets/tile-ledger.svg" width="49%" alt="Ledger: a work log for anyone paid by the hour. Were you paid right? An iPhone app."></a>
<a href="https://play.the-undesirables.com"><img src="assets/tile-syndicate.svg" width="49%" alt="The Syndicate: build a crew, take the city. Free, plays in your browser, no wallet."></a>
<a href="https://the-undesirables.com"><img src="assets/tile-undesirables.svg" width="49%" alt="The Undesirables: 4,444 AI characters with rivals."></a>
<a href="https://the-undesirables.com/terminal"><img src="assets/tile-cards.svg" width="49%" alt="Card prices: search trading cards, free."></a>
</p>

## 🔧 For builders

<details>
<summary><b>🤖 Give your AI agent these tools (free)</b></summary>

Paste **`https://mcp.the-undesirables.com`** into any app that takes MCP servers. No key, no account.

- **[Oracle API](https://oracle.the-undesirables.com/docs)**: trading-card prices, graded cards and sports. Every call is free; paid calls have been paused since 2026-10-02.
- **[MCP server](https://pypi.org/project/undesirables-mcp-server/)** <img src="https://img.shields.io/pypi/v/undesirables-mcp-server?label=&color=1f6feb" alt="latest version" align="top">: the same tools, running on your own computer.
- **[LitVM MCP server](https://github.com/sailorpepe/litvm-tcg-oracle-mcp)** <img src="https://img.shields.io/pypi/v/litvm-tcg-oracle?label=&color=1f6feb" alt="latest version" align="top">: card prices you can check against the blockchain.
- **[ElizaOS plugin](https://www.npmjs.com/package/plugin-undesirables)** <img src="https://img.shields.io/npm/v/plugin-undesirables?label=&color=1f6feb" alt="latest version" align="top">: gives an agent an Undesirable's personality, plus live card and sports data.
- **[Card plugin for ElizaOS](https://www.npmjs.com/package/@undesirables/plugin-tcg-oracle)** <img src="https://img.shields.io/npm/v/@undesirables/plugin-tcg-oracle?label=&color=1f6feb" alt="latest version" align="top">: only the card tools.
- **[Syndicate plugin](https://www.npmjs.com/package/plugin-syndicate)** <img src="https://img.shields.io/npm/v/plugin-syndicate?label=&color=1f6feb" alt="latest version" align="top">: lets an agent play The Syndicate.
- **[Tools for Chrome's built-in agents](https://github.com/sailorpepe/tcg-oracle-webmcp)** and a **[price card for your own website](https://github.com/sailorpepe/tcg-oracle-widget)**.

</details>

<details>
<summary><b>🎴 What the card oracle serves today</b></summary>

**US dollar prices stopped on 2026-09-07**, when their source went away. They're still shown, always with that date, and calls that need fresh dollar prices are switched off.

- **Japanese cards:** what dealers ask and what they pay, every day, across 24 games.
- **Graded cards:** what sellers ask on eBay, and example loan terms worked out from 14 months of history.
- **[Sports](https://oracle.the-undesirables.com/sports):** the likely range of a player's next 7 days. Still being tested; only stats that pass the daily check are shown.
- **Track record:** predictions are locked on the blockchain before anyone knows the result, then graded in public.

</details>

<details>
<summary><b>🍄 How the 4,444 characters work</b></summary>

Each Undesirable's art decides its personality, and the same art always gives the same personality. Every minted one makes three calls a week on Japanese card prices. The calls are locked on the blockchain first and graded later, so nobody can quietly rewrite them.

- **[Leaderboard](https://the-undesirables.com/souls):** who's calling it right.
- **[Soul Explorer](https://the-undesirables.com/soul):** look one up and download its files, or add one to an ElizaOS agent with `npm i plugin-undesirables`.

</details>

<details>
<summary><b>⛓️ 14 live contracts</b></summary>

**Base (6)**

- **[Merkle Price Oracle](https://basescan.org/address/0xE49104b3d540CBA4BFFe3B73bc06e910A3A7da4e):** one daily fingerprint of the whole price list, so anyone can prove a price wasn't changed
- **[Graded Price Oracle](https://basescan.org/address/0x2f1a99A834de7fAD747F2765B37a29C8997B3b42):** the same for PSA, BGS and CGC graded cards
- **[Soul Prediction Oracle](https://basescan.org/address/0x8baE2F638507E3a32715F0CB8649d079813475eB):** the characters' weekly calls, locked
- **[Soul Results Oracle](https://basescan.org/address/0x05f349AfE8780Ffe943CD8126fFb0e199138071A):** how those calls turned out
- **[Prediction Registry](https://basescan.org/address/0xA6796c86E9f9019B6ff2a5044be8D0211aB344cD):** every other forecast, locked before its date
- **[Sports Stats Registry V2](https://basescan.org/address/0x2eaf3C3eBa409A5f993990A4B99FF23b08D7E419):** daily sports stats and the daily card price panel

**LitVM LiteForge, a test network (8)**

- **[Merkle Price Oracle](https://explorer.testnet.liteforge.zeeve.net/address/0x20A812309AD14aa39B59aE2791972dfe8dDDe80E)** · **[Graded Price Oracle](https://explorer.testnet.liteforge.zeeve.net/address/0x6cca6D7727525595D3A5A1197133086507b82f17)** · **[Soul Prediction Oracle](https://explorer.testnet.liteforge.zeeve.net/address/0x5503D08D7D167eE23AcE818bff1a00eF77A76dBF)** · **[Soul Results Oracle](https://explorer.testnet.liteforge.zeeve.net/address/0x6f36dD393C399e7E739d4bb95091c42fEC3E5c6f)** · **[Prediction Registry](https://explorer.testnet.liteforge.zeeve.net/address/0x6C53bFcA4DfE2ed4B5852ce771e91B83A4f097b9)** · **[Sports Stats Registry V2](https://explorer.testnet.liteforge.zeeve.net/address/0x9b681D78fC073ffca741ac613Fd28B1914A44Ae9):** the same jobs as on Base
- **[TCG Price Oracle V2](https://explorer.testnet.liteforge.zeeve.net/address/0x697bF6AE96fb05a47106abd012C39855A16a720E):** average prices of 50 well-known cards, paused while the dollar prices are frozen
- **[Weather Oracle](https://explorer.testnet.liteforge.zeeve.net/address/0x9955afC8AE25405ed9FcE66c23fa8E02eB3b6696):** fingerprints of official weather readings for 10 US cities, every 15 minutes

<sub>Earlier experiments on two other test networks (Mantle Sepolia and Casper) ended on 2026-07-21.</sub>

</details>

<details>
<summary><b>🧭 How it all fits together</b></summary>

```mermaid
flowchart LR
    D[("Japanese card prices · graded cards<br/>sports stats · product list")] --> O["The oracle"]
    O --> R["One daily fingerprint<br/>of everything"]
    R --> B["Base"]
    R --> L["LitVM test network"]
    O --> API["Free API"]
    O --> MCP["MCP server for AI agents"]
    API --> GAME["The Syndicate"]
    SOULS["4,444 characters<br/>make weekly calls"] --> R
    R --> GRADE["Graded on the blockchain"] --> SOULS
```

</details>

<details>
<summary><b>📊 The numbers, updated every day</b></summary>

<!-- numbers:start -->
```
456,716      Products indexed across 25+ TCG games
109,091,007  Price history data points (USD frozen at 2026-09-07)
290,314      Products in the Merkle proof tree (USD frozen at 2026-09-07, roots on Base + LiteForge)
378,767      Japanese-print cards priced daily across 24 games
174,782      of those carrying BOTH an ask and a dealer buyback bid
13,332       Predictions locked in the latest weekly soul cohort (whole 4,444-soul family)
900          Calls graded per weekly cohort into write-once on-chain results roots
300          Souls competing on the public leaderboard
4,143        Sealed souls making the same calls, records hidden until mint
50           Blue-chip cards on the TWAP feed (USD frozen at 2026-09-07; the updater skips rather than re-push stale prices)
44           API endpoints listed (all 44 free — pay-per-call paused since 2026-10-02, 7 suspended while the USD panel is frozen)
25           MCP oracle tools (hosted endpoint + stdio package)
26           AI agent skills in the ElizaOS plugin, 9 of them with live data
4,444        NFTs generated (ERC-721)
196          Solidity test cases passing
```
<sub>auto-refreshed daily from the live oracle · last refresh 2027-01-02</sub>
<!-- numbers:end -->

</details>

<details>
<summary><b>🛠️ Built with, and my agent's ID</b></summary>

Solidity, Python, TypeScript, Swift, Rust, React, Next.js, Tauri, Node.js and Ollama. On Ethereum, Base and LitVM.

**Technocore / Flop Network DID:** `did:key:z6MkwUtAH2pSAQKx8e37m4mKErz4qtLrfqDA98BV2LLSHQab`

That key signs the oracle's daily fingerprints in [`/r/d-undsr-oracle`](https://technocore.chat/r/d-undsr-oracle), and anyone can check them against the contracts above.

</details>

---

<p align="center">
<a href="https://x.com/sailorpepe_eth">@sailorpepe_eth</a> · <a href="https://x.com/undesirables_ai">@undesirables_ai</a> · <a href="https://the-undesirables.com">the-undesirables.com</a> · <a href="https://discord.gg/DHfXkXkFpK">Discord</a><br>
<sub>THE UNDESIRABLES LLC</sub>
</p>
