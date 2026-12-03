# Ryze AI connector

This plugin connects Claude Code to the Ryze AI MCP server at `https://connector.get-ryze.ai/mcp`.

Claude can search the public Meta Ad Library by Page, keyword or website. Connect Meta Ads or Google Ads in Ryze to read your own account data. Choose up to 20 workspaces to share. The connector shows tools for the platforms in those workspaces.

## Install

After adding this repository's marketplace, run this in Claude Code:

```
/plugin install ryze-connector@meta-ad-library-mcp
```

In Claude.ai or Claude Desktop, go to Settings > Connectors > Add custom connector and paste the server address. Start a new chat after connecting. See the [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-meta-ad-library-mcp&utm_content=connector_readme_claude).

If you connect another platform in Ryze later, remove the connector, add it again and start a new chat.

## Permissions

The skills ask you to approve the search count. **No change on its own.** Only the creative brief can pause one ad, after you confirm its ID and a replacement is delivering in the same ad set. In Claude, set write and delete tools to Needs approval. See the [Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-meta-ad-library-mcp&utm_content=connector_readme_permissions).

To remove the plugin: `/plugin uninstall ryze-connector@meta-ad-library-mcp`.
