[![Rajeev Bera | Think Like an Architect. System design, trade-offs and real-world decisions.](assets/banner.png)](https://rajeevbera.com/guide)

## I help developers think like software architects.

<img align="right" width="145" src="assets/guide.webp" alt="Cover of Think Like an Architect by Rajeev Bera">

You’ve just proposed adding a cache. Someone asks, **“How long can we afford to show the wrong price?”**

That’s the question I want you to feel ready to answer.

My free PDF, **Think Like an Architect**, gives you three diagrams to bring to your next design review.

- When should you split an app into services?
- Which tasks can wait in a queue?
- When does a cache make things worse?

<a href="https://rajeevbera.com/guide"><img src="assets/guide-button.png" width="246" alt="Get the free guide by email"></a>

You’ll also get my system design emails. Unsubscribe anytime.

<br clear="right">

## What happens when the receipt fails?

A customer pays for a pair of shoes. The order is saved, but the email service goes down. What should the customer see?

If checkout says “Try again”, they might pay twice. Here’s how I’d design it.

![Checkout saves the order and a receipt request in one transaction, then returns the order number. A worker sends the receipt separately and retries failures.](assets/checkout.png)

**The customer gets an order number straight away.** We can retry the receipt later because we saved the request alongside the order.

There’s a cost. Our team now has to spot stuck receipts and prevent duplicate sends. I’d accept that extra work to keep an email outage from interrupting checkout.

Try this in your next review. **Which part of this request does the customer actually need to wait for?**

## Why I care about these decisions

![Rajeev Bera working at the United Nations in Denmark in 2011](assets/denmark.webp)

In 2011, I joined the United Nations in Denmark for my first international role. That’s me at my desk. I later moved to the UK, where I’ve worked with organisations including the NHS and CGI.

In August 2026, I tried to build software without editing a single line by hand. In under 90 days, I built a live website and two prototypes. AI wrote over 100,000 lines of code.

The part I still had to do? Decide what should happen when things went wrong. AI could build either version of that checkout. I had to choose which one a customer would experience.

I’ve written more than 100 technical articles, including pieces for [C# Corner](https://www.c-sharpcorner.com/article/ask-more-from-git-cool-tips/), [Opensource.com](https://opensource.com/users/acompiler) and [DZone](https://dzone.com/articles/exploratory-programming-challenges-and-keys-to-suc). [Read my story](https://rajeevbera.com/about).

## Two C# projects to explore

| Project | What it does | A design question to try |
| --- | --- | --- |
| [**SimpleServer**](https://github.com/rajeevbera/SimpleServer) | Serves a local static website from a folder you choose. | How would you keep requests inside that folder? |
| [**ClipboardManager**](https://github.com/rajeevbera/ClipboardManager) | Keeps a history of copied text on Windows. | How would you stop a copied password from ending up in the history? |

If you have a different approach, open an issue on the project and tell me what you’d change and why.

## Latest videos

<!-- VIDEOS:START -->
<table>
<tr>
<td colspan="2" align="center" valign="top">
<a href="https://www.youtube.com/watch?v=zCLxf3RC6QQ">
<img src="https://i.ytimg.com/vi/zCLxf3RC6QQ/maxresdefault.jpg" width="640" alt="Watch Git Full Course From Beginner to Advanced – Master Git Like a Pro"><br>
<strong>Git Full Course From Beginner to Advanced – Master Git Like a Pro</strong></a>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="https://www.youtube.com/watch?v=WDCqKIwMwW4">
<img src="https://i.ytimg.com/vi/WDCqKIwMwW4/mqdefault.jpg" width="320" alt="Watch Git Like a Pro: Master Automation and Hooks"><br>
<strong>Git Like a Pro: Master Automation and Hooks</strong></a>
</td>
<td width="50%" align="center" valign="top">
<a href="https://www.youtube.com/watch?v=6utk-RqgQnE">
<img src="https://i.ytimg.com/vi/6utk-RqgQnE/mqdefault.jpg" width="320" alt="Watch Git Like a Pro: Master Merge, Rebase and Cherry-Pick"><br>
<strong>Git Like a Pro: Master Merge, Rebase and Cherry-Pick</strong></a>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<a href="https://www.youtube.com/watch?v=3nolxdc64A8">
<img src="https://i.ytimg.com/vi/3nolxdc64A8/mqdefault.jpg" width="320" alt="Watch Git Like a Pro: From Commands to Pull Requests"><br>
<strong>Git Like a Pro: From Commands to Pull Requests</strong></a>
</td>
<td width="50%" align="center" valign="top">
<a href="https://www.youtube.com/watch?v=hDvkGbSz6t0">
<img src="https://i.ytimg.com/vi/hDvkGbSz6t0/mqdefault.jpg" width="320" alt="Watch Git Fundamentals: What They Don&#x27;t Tell You in Tutorials"><br>
<strong>Git Fundamentals: What They Don&#x27;t Tell You in Tutorials</strong></a>
</td>
</tr>
</table>
<!-- VIDEOS:END -->

[Browse all videos](https://www.youtube.com/@RajeevBera/videos) · [Read my articles](https://rajeevbera.com/articles)

## What are you designing right now?

If you’re weighing two approaches, [send me the decision you’re stuck on](https://rajeevbera.com/contact). Tell me what you’re building and what could go wrong. I might walk through it in a future video.

**[Get Think Like an Architect and join my email list](https://rajeevbera.com/guide)**
