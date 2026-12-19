# Shuffle Social Calendar

Find out which connected social profiles have no posts lined up for the week. This read-only skill gives you a short table of scheduled and empty days, flags accounts it could not check and suggests what to make next.

If you want your AI assistant to **create a video and post it to Instagram or TikTok**, use the [full Shuffle connector](https://www.textshuffle.com/mcp). It can generate content, show you a draft and publish approved posts across connected accounts, now or later. This skill only reviews the calendar.

## Install

In a project that uses an agent compatible with [Agent Skills](https://agentskills.io/), run the [Skills CLI](https://github.com/vercel-labs/skills) and choose your agent when prompted.

```sh
npx skills add cherry-nft/shuffle-social-calendar --skill shuffle-social-calendar
```

You can also get the skill from [ClawHub](https://clawhub.ai/cherry-nft/skills/shuffle-social-calendar). Installing it does not connect a social account or authorize access.

## Try it with an example

You can try the skill in a private chat without signing in. Give the assistant a list of dates and platform names.

> Use Shuffle Social Calendar with these example dates only. For the week of December 21–27, 2026 in Los Angeles, our café has Instagram posts scheduled for Monday and Friday. TikTok has none. YouTube data is unavailable. Which days are open?

| Profile | Scheduled | Open days |
| --- | --- | --- |
| TikTok | None | All seven days |
| Instagram | Monday, Friday | Tuesday through Thursday, Saturday and Sunday |
| YouTube | Unknown | Unknown |

A useful next step is to film the first tray of pastries coming out of the oven for Monday’s TikTok. Nothing is posted by this skill.

## Check a connected calendar

1. Follow the [Shuffle setup guide](https://www.textshuffle.com/mcp) in an MCP-compatible assistant. Use an existing authorized connection with `accounts:read` for the lookup.
2. In a private chat, specify the brand, the profiles to check, the date range and the time zone. Confirm that the assistant may read the schedule.
3. Ask, “Which of the café’s connected Instagram and TikTok profiles need a post next week? Show me scheduled and open days in Pacific time.”

The lookup uses only `shuffle_read_accounts`. The connection can return profiles for multiple brands and unpublished captions or media links. The report uses the selected profiles and dates. An incomplete response counts as unknown. Drafts and posts scheduled elsewhere may exist.

Never paste passwords or API keys into chat. The skill does not connect accounts, access inboxes, spend generation credits, edit drafts or publish posts. Your assistant provider may charge for model usage.

## License

[MIT No Attribution (MIT-0)](LICENSE) covers the skill and this documentation. Shuffle service access is separate.
