<div align="center">

<img src="assets/banner.png" alt="Awesome Kimi K3.2 Flash" width="100%">

# Awesome Kimi K3.2 Flash [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**Everything worth knowing about Moonshot AI's Kimi K3.2 Flash: what people built with it, honest reviews, tips that actually help, and a tracker for the open weights.**

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Links](https://github.com/dore202eth/awesome-kimi-k3.2-flash/actions/workflows/links.yml/badge.svg)](https://github.com/dore202eth/awesome-kimi-k3.2-flash/actions/workflows/links.yml)

</div>

> Kimi K3.2 Flash was released on **December 22, 2026**. The official Kimi API went live on **December 28, 2026**; open weights are still promised "in the coming weeks". ⭐ Star or 👀 Watch this repo to get notified the day the weights land.

## Contents

- [At a glance](#at-a-glance)
- [How to use it today](#how-to-use-it-today)
- [Pricing](#pricing)
- [Open weights tracker](#open-weights-tracker)
- [Showcase](#showcase)
- [Reviews and benchmarks](#reviews-and-benchmarks)
- [Tips that actually help](#tips-that-actually-help)
- [Ecosystem: tools for Kimi Code](#ecosystem-tools-for-kimi-code)
- [Official resources](#official-resources)
- [Contributing](#contributing)

## At a glance

| | Kimi K3.2 Flash |
|---|---|
| Maker | Moonshot AI |
| Released | 2026-12-22 |
| Position | First "Flash" model: smaller, faster, cheaper than Kimi K3.1 Pro |
| Context window | 1M tokens |
| Input | Text, image, video |
| Reasoning effort | Low · High · Max |
| Good at | Coding, agentic tasks, browser use, document extraction, video/motion work |
| Hardware | Also optimized for Huawei Ascend 950DT and T-Head Zhenwu M890 |
| Open weights | Announced, not released yet ([tracker](#open-weights-tracker)) |

Moonshot is upfront that **K3.1 Pro is still stronger on hard tasks** and that a gap remains to other frontier models. Flash is built for volume, speed and price. Source: [official blog](https://www.kimi.ai/blog/kimi-k3-2-flash).

## How to use it today

| Where | How |
|---|---|
| [Kimi.ai](https://www.kimi.ai/) | Pick K3.2 Flash in the model menu |
| Kimi app | iOS, Android, HarmonyOS (update to latest) |
| [Kimi Work](https://www.kimi.ai/products/kimi-work) | Desktop app for Windows and macOS |
| [Kimi Code](https://www.kimi.ai/code) | Run `/model` and choose Kimi K3.2 Flash |
| [Kimi API Platform](https://platform.kimi.ai/) | Live since 2026-12-28, model ID `kimi-k3.2-flash`, $1 minimum top-up ([quickstart](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)) |
| [OpenRouter](https://openrouter.ai/moonshotai/kimi-k3.2-flash) | Self-serve API since 2026-12-25, model ID `moonshotai/kimi-k3.2-flash`, same list prices |
## Pricing

Official API prices per 1M tokens (official API live since 2026-12-28):

| | Price |
|---|---|
| Input | $0.30 |
| Output | $1.20 |
| Cached input | $0.006 (98% off) |
| 5-minute cache write | $0.30 |
| 1-hour cache write | $0.60 |

In China, launch coverage quotes ¥2 input / ¥8 output / ¥0.04 cached per 1M tokens ([AGI Hunt](https://agihunt.info/en/p/1a29cf77b40231cda3cf6cd738e)).

💡 One early tester ran 30 autonomous Three.js/WebGL builds for **$22.03 total** ($0.72 median per scene) with a **98.6% cache hit rate** ([post](https://www.sandbase.ai/lab/ai-videos/kimi-k3-2-flash/2135257579261399425)). Long agent loops get very cheap once the cache is warm.

## Open weights tracker

| Item | Status |
|---|---|
| Announcement | ✅ "We'll open the model weights in the coming weeks" (Dec 22, 2026) |
| Hugging Face repo | ⏳ Not published |
| Model card / license | ⏳ Unknown |
| Parameter count | ⏳ Not disclosed |
| GGUF / quantized builds | ⏳ Waiting on weights |
| vLLM / SGLang / llama.cpp support | ⏳ Waiting on weights |
| Public API | ✅ 2026-12-28 official [Kimi API Platform](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) (`kimi-k3.2-flash`) · ✅ 2026-12-25 self-serve via [OpenRouter](https://openrouter.ai/moonshotai/kimi-k3.2-flash) |
This table is updated as soon as anything ships. Seen something first? [Open an issue](https://github.com/dore202eth/awesome-kimi-k3.2-flash/issues/new?template=new-entry.md).

## Showcase

Things people built with Kimi K3.2 Flash. Every entry links to its original source.

### 3D and WebGL

- **A Thousand Li of Rivers and Mountains in 3D**: the Song-dynasty painting turned into an explorable Three.js world, all geometry generated in code, one shot in 42 minutes on High. ([ifanr](https://www.ifanr.com/1703628))
- **Marquis Yi bronze bells hall**: a virtual museum with a playable bell set, sounds synthesized live with Web Audio, 15 minutes on High. ([ifanr](https://www.ifanr.com/1703628))
- **International Space Station simulator**: ~30 modules, robotic arm, docking, day/night orbit and telemetry, first version in about half an hour. ([Zhidx](https://zhidx.com/p/622602.html))
- **City crossroads miniature**: single-file offline HTML with traffic lights, night mode and self-checked timing bugs. ([Zhidx](https://zhidx.com/p/622602.html))
- **42 autonomous visual builds**: ferrofluid, optical caustics, an anime sword duel, GLSL watercolor and a 3D pop-up book, run in parallel through Claude Code. ([SandBase Lab](https://www.sandbase.ai/lab/ai-videos/kimi-k3-2-flash/2135257579261399425))
- **Rocket launch, four models compared**: K3.2 Flash finished in 9 minutes for $0.37, rated on par with Sonnet 5.6 ($5) in the author's test. ([SandBase Lab](https://www.sandbase.ai/lab/ai-videos/kimi-k3-2-flash/2135359578791673967))
- **Pelican zoo on bikes**: pelican, giraffe, tiger and panda riding together, about ¥6 for an hour of work. ([ifeng / ifanr](https://tech.ifeng.com/c/8z4ERrYC7pY))

### Video and motion from code

- **Perfume product ad in code**: glass, liquid gold, refraction and caustics rendered by the model, following Peter Gostev's C++ video skill. ([ifanr](https://www.ifanr.com/1703628))
- **Ink-wash 3D landscape**: one drop of ink grows into a full 3D shan-shui world. ([ifanr](https://www.ifanr.com/1703628))
- **Chang'an pop-up book, snowy greenhouse, storm in a bottle**: front-end tests in a Bilibili review. ([Bilibili](https://www.bilibili.com/video/BV1AUUrz8E7d))
- **Community video collection**: [LeonEthan/awesome-kimi-k3-2-flash-videos](https://github.com/LeonEthan/awesome-kimi-k3-2-flash-videos).

### Multimodal

- **Photo to Blender scene via MCP**: a winter train-station photo rebuilt in 3D, including the sides the photo never showed. ([Zhidx](https://zhidx.com/p/622602.html))
- **Video bug spotting**: found a vanishing object and a 60 to 12 fps drop in a clip within about 2 seconds. ([AGI Hunt](https://agihunt.info/en/p/1a29cf77b40231cda3cf6cd738e))
- **Finding the right moment in a video**: a practical walkthrough using a 00:18 timestamp review. ([Codiatech](https://codiatech.com/en/blog/kimi-k3-2-flash-video-review))
- **Image to animated HTML**: a belly-dancer illustration recreated as an interactive animation; strong on details, weaker on anatomy. ([MindStudio](https://www.mindstudio.ai/blog/kimi-k3-2-flash-first-look), [Stork.AI](https://www.stork.ai/blog/kimi-k32-flash-tested-on-everyday-work))

### Games

- **Godot 4 miniature garden**: Moonshot's own RL-checkpoint comparison, with progressively better lighting and glass. ([official blog](https://www.kimi.ai/blog/kimi-k3-2-flash))
- **How to check an AI game prototype**: a frame-by-frame look at the garden demo. ([Shipping Skool](https://www.shippingskool.com/guides/kimi-k32-flash-bench-test))

## Reviews and benchmarks

| Source | Takeaway |
|---|---|
| [Official blog](https://www.kimi.ai/blog/kimi-k3-2-flash) | Ahead of similar-size models; Pro and frontier models still stronger |
| [DEV: "6 wins in 33"](https://dev.to/frankchu/6-wins-in-33-kimi-flash-is-cheap-not-frontier-15e8) | Wins 6 of 33 launch-table rows outright: cheap, not frontier |
| [MindStudio first look](https://www.mindstudio.ai/blog/kimi-k3-2-flash-first-look) | Good root-cause analysis on billing docs, but some math slips |
| [AGI Hunt](https://agihunt.info/en/p/1a29cf77b40231cda3cf6cd738e) | 50-way concurrent JSON in 1.5 s; strong for engineering, DeepSeek better for prose |
| [Zhidx hands-on](https://zhidx.com/p/622602.html) | ~240 tokens/s decode during long sessions; self-checks its own output |
| [Bilibili back-end test](https://www.bilibili.com/video/BV1AUUrz8E7d) | Flash-sale system scored 80.8, 4th place |
| [BestHub](https://www.besthub.dev/articles/kimi-k3-2-flash-tested-flagship-3d-and-video-skills-at-78-lower-cost-21c8e2d905c6) | Matches Pro on 3D web and code-video tasks at 78% lower median cost |
| [ifanr](https://www.ifanr.com/1703628) | A dozen creative builds; "cheap enough to stop worrying about quota" |

## Tips that actually help

Collected from the official known-limitations list and early testers.

1. **Use Low or High effort for daily work.** Max overthinks and keeps polishing long after it is done. Save Max for genuinely hard problems. ([official](https://www.kimi.ai/blog/kimi-k3-2-flash))
2. **Ask for a length.** It over-explains. "Answer in 3 bullets" or "one sentence" works.
3. **Fence it in.** It can wander outside the task folder. Name the folder in the prompt and add scope rules to `AGENTS.md`. In one test, two lines in AGENTS.md took off-task edits to zero ([ai-game.dev](https://ai-game.dev/blog/kimi-k3-2-flash-game-development)). A ready-made file is in [`templates/AGENTS.md`](templates/AGENTS.md).
4. **Keep the prefix stable** so the cache hits. Cached input is 50x cheaper than fresh input.
5. **Pair it with K3.1 Pro.** Pro plans and reviews, Flash subagents explore, edit and test in parallel. This is Moonshot's own recommended setup.
6. **Feed it video.** Screen recordings of a bug, with a written expected behavior, are a fast way to get a timestamped diagnosis. Verify the frames yourself.

More in [`tips.md`](tips.md).

## Ecosystem: tools for Kimi Code

Community projects around Kimi Code, where K3.2 Flash runs today. Unofficial; check each repo before installing.

- [kimi-code-hud](https://github.com/yuwenlong/kimi-code-hud): live status line with quotas and context usage.
- [kimi-code-tps](https://github.com/longbow1998/kimi-code-tps): TPS and time-to-first-token overlay for the web UI. Read-only, local.
- [kimi-sessions-viewer](https://github.com/ismdevteam/kimi-sessions-viewer): read-only web viewer for Kimi Code CLI sessions.
- [kimi-subagent](https://github.com/caorenmei/kimi-subagent): subagent orchestration plugin.
- [costoscope](https://github.com/wsjz/costoscope): local cost ledger for Claude Code, Codex CLI, Kimi Code and more.
- [agent-usage-hub](https://github.com/hshenhao97-debug/agent-usage-hub): read-only usage and cost dashboard across coding agents.
- [kimi-k3-2-flash-cost-calculator](https://github.com/Junhao-319/kimi-k3-2-flash-cost-calculator): cost calculator.

## Official resources

- [Launch blog: Meet Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash)
- [Kimi.ai](https://www.kimi.ai/)
- [Kimi Code](https://www.kimi.ai/code)
- [Kimi Work](https://www.kimi.ai/products/kimi-work)
- [Kimi API Platform](https://platform.kimi.ai/)

## Contributing

Built something with Kimi K3.2 Flash? Found a review, a benchmark or a trick? Add it. Read [CONTRIBUTING.md](CONTRIBUTING.md); one link per pull request, original source only.

## License

[CC0 1.0](LICENSE). This list is not affiliated with Moonshot AI. Product names belong to their owners.
