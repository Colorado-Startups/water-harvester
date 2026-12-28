# Contributing to Water Harvester

Thank you for helping build an open, honest, community-designed **Water Harvester**. Everyone follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Work tracking

- **Feature or improvement mini-plans:** track on the [Water Harvester Project Board](https://github.com/orgs/Colorado-Startups/projects/71).
- **Bugs, fact corrections, and quick fixes:** open a [GitHub Issue](https://github.com/Colorado-Startups/water-harvester/issues).
- **Research ideas, physics debate, and 3D showcases:** post in [Discussions](https://github.com/Colorado-Startups/water-harvester/discussions).

## Submitting a pull request

1. Fork and branch from `main`.
2. Enable local hooks once per clone: `git config core.hooksPath .githooks`.
3. Run fast checks:
   ```bash
   python3 04_tools/voice_lint.py --self-test
   bash .claude/hooks/pm-check-voice.sh --self-test
   bash .claude/hooks/pm-guard-bypass.sh --self-test
   bash .githooks/pre-commit --self-test
   ```
4. Sign off every commit (`git commit -s`) to certify the Developer Certificate of Origin.
5. Open a pull request. Complete honest verification notes and keep zero em dashes and zero spaced en dashes.

## Honesty rules

- Thermodynamics floor: condensing 1 L of water vapor moves roughly 0.63 kWh (2.26 MJ) of latent heat. Never claim free energy or perpetual yield.
- Keep dry-air drinking-water capture separate from bulk agricultural/municipal zero-waste solar desalination of salty Mancos Shale and Colorado River runoff.
- Credit MIT (Prof. Evelyn Wang lab), UC Berkeley (MOF-303), UT Austin (hygroscopic hydrogels), and USGS Shiklomanov estimates accurately.

## Licensing

Contributions enter under **CC0 1.0** for docs, specs, CAD, and 3D, and **CC0 1.0 OR 0BSD** for code. See [LICENSING.md](LICENSING.md).
