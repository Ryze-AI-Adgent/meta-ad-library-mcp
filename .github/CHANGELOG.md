# Changelog

## [1.2.0] - 2026-12-02

- Add a tested snapshot comparison quickstart and terminal preview.
- Add an Ad Library capture coverage skill and document hosted search prerequisites.

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.1.0] - 2026-12-01

First release of the Meta Ad Library skills. The version number follows the rest of the Ryze open-source series.

Short descriptions for the Claude.ai archives:
- `meta-ad-library-competitor-teardown`: Meta Ad Library competitor teardown for Claude: creative families, hooks, angles, formats, offers and the longest-running ads of one Facebook or Instagram advertiser.
- `meta-ad-library-angle-map`: Meta Ad Library offer and angle map for Claude: which angles and offers 2 to 5 competitors repeat on Facebook and Instagram, and which nobody runs.
- `meta-ad-library-creative-brief` turns long-running competitor ads into three original concepts and a test setup for Facebook and Instagram.
- `meta-ad-library-longevity-tracker`: Meta Ad Library longevity tracker for Claude: compares two captures of competitor ads to show what is new, still running, stopped or growing.

### Added
- Four skills that work from a capture sheet of the Meta Ad Library, pasted ad cards or screenshots: `meta-ad-library-competitor-teardown`, `meta-ad-library-angle-map`, `meta-ad-library-creative-brief`, `meta-ad-library-longevity-tracker`.
- A capture guide and sheet template (`skills/<skill>/references/capture-guide.md`, `examples/data/`), because the library has no download button for ordinary ads.
- One angle and offer list shared by the skills (`references/angles.md`), so counts can be compared between competitors and between captures.
- With Ryze AI connected, Claude searches the Meta Ad Library after you approve the search count.
- Sample data (three made-up brands, two captures four weeks apart), a recorded run per skill in `examples/`, and tests with expected results recalculated by a script.
- "No change on its own": the skills only read. The creative brief skill may pause one of your own ads that a new test ad replaces, only after you confirm it, with Ryze connected.

### Release QA

- Shortened the README and set out the manual and connected data steps in each skill.
- Clarified search approval, partial captures, confirmed stops and checks that can repeat on a schedule.
- Updated the creative brief to keep test conditions comparable and require approval for an exact ad pause.
- Reran all four workflows on the sample captures and refreshed the reports and comparison animation.
