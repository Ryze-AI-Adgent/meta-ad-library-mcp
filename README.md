<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-meta-ad-library-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Meta Ad Library MCP and Claude Skills</h1>

<p align="center">Compare two public Meta Ad Library snapshots by Library ID and use the changes to build a competitor research brief. Five Claude skills help you track ad longevity, review competitors, map creative angles, draft briefs and check capture coverage.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#try-the-csv-example">Try the CSV example</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-meta-ad-library-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Meta Ad Library MCP and Claude Skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Compare supplied Meta Ad Library captures and identify patterns | ✅ | ✅ |
| Build a competitor research brief from observed ads | ✅ | ✅ |
| Run a live Ad Library keyword search from chat | ❌ | ✅ |
| Query the named advertiser Page ID by country and active status through the hosted tool | ❌ | ✅ |

These skills compare competitor ads from the examples you collect without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time searching the Meta Ad Library from chat.

## Install the Claude skills

**Claude Code from a local checkout or extracted ZIP.** Open the package root in Claude Code and run these commands:

```text
/plugin marketplace add .
/plugin install meta-ad-library@meta-ad-library-mcp
```

To try a skill, open a new chat and use its [sample files and example prompts](examples/README.md). If you have access to the GitHub repository, add its marketplace with `/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-meta-ad-library-mcp` and install the plugin shown above. [Claude Code marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace)

**Claude.ai or Claude Desktop.** With Skills and code execution available in your client, upload one skill ZIP under Customize → Skills. The ZIP contains a skill folder with its SKILL.md and any references. Get the example CSVs from the source ZIP.

## Try the CSV example

Run this command from the extracted source directory with Python 3.8 or later. It uses synthetic CSVs and needs only the Python standard library.

```sh
python examples/quickstart.py examples/data/ad-library-2026-11-02.csv examples/data/ad-library-2026-11-30.csv
```

Expected excerpt

```text
Ireland | 2026-11-02 to 2026-11-30 | 28 days
9 new | 18 still observed | 2 no longer observed
1 explicitly moved from active to inactive
```

Use the same Pages, country, ad category, filters and result depth on both dates. Format the columns as shown in the sample CSV. If an ad is missing from the second snapshot, its current status is unknown. Use the changes you observed to plan creative research. Profitability, conversion rates and return on ad spend require advertiser data. [Platform documentation](https://business.facebook.com/ads/library/)

## Skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [Competitor teardown](skills/meta-ad-library-competitor-teardown/SKILL.md) | "Break down this competitor's ads." | Creative families, hooks, formats, offers and ages for one advertiser |
| [Angle map](skills/meta-ad-library-angle-map/SKILL.md) | "What angles do these competitors use?" | A side-by-side count of messages and offers across two to five advertisers |
| [Creative brief](skills/meta-ad-library-creative-brief/SKILL.md) | "What should our next Meta ads be?" | Three original concepts with hooks, storyboards and a test setup |
| [Longevity tracker](skills/meta-ad-library-longevity-tracker/SKILL.md) | "What did competitors launch or stop?" | New, growing and stopped creative families across two captures |
| [Capture coverage](skills/meta-ad-library-capture-coverage/SKILL.md) | "Did these captures cover all the selected Pages?" | Scope, missing locations or Pages, and capture gaps |

## Connect live data through [Ryze](https://www.get-ryze.ai/)

This repository provides Claude skills and a separate configuration for the [Ryze](https://www.get-ryze.ai/)-hosted MCP endpoint. [Ryze](https://www.get-ryze.ai/) documents a public Ad Library search tool via its OAuth connector. Install `ryze-connector@meta-ad-library-mcp` in Claude Code and use `/mcp` to sign in to [Ryze](https://www.get-ryze.ai/). In Claude.ai or Claude Desktop, use the custom-connector UI where available. The public Ad Library and the connected advertiser account provide different data. You need advertiser permissions to read account reports. [Ryze tool and setup documentation](https://www.get-ryze.ai/developers?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-meta-ad-library-mcp&utm_content=readme_library_tools) · [Plan terms](https://www.get-ryze.ai/pricing?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-meta-ad-library-mcp&utm_content=readme_plan_terms)

Before using hosted search, confirm what to search and the maximum number of metered calls. Keep write and delete tools on Needs approval. The CSV example compares snapshots locally. Test hosted authentication and live search separately in a connected workspace. [Connector configuration](connector/README.md)

## Contributing

Send mislabeled results or examples using synthetic or redacted data. See [CONTRIBUTING.md](.github/CONTRIBUTING.md).

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills): Claude skills to audit conversion counts, reconcile order IDs and gate checkout tracking changes from exports.
- [Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills): Google Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for account audits, search terms, Smart Bidding, and Performance Max.
- [Ryze AI - Meta Ads Claude Skills for Facebook and Instagram Ads](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-meta-ads-skills): Meta Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for Facebook and Instagram audits, creative fatigue, overlap, and A/B tests.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
