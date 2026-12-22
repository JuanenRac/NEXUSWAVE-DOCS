# Changelog

## [Unreleased]

- The README generator states that NEXUSWAVE-AUDIO-DSP has an optional peak limiter for the composite, off by default, in the status row and the feature list, in the eight languages.
- The README generator states what NEXUSWAVE-AUDIO-DSP now does: sources at 44.1, 48, 88.2 and 96 kHz, PS and RadioText with the whole basic RDS character set, and RDS sent only once a programme identification is set.
- The decisions list the supported source rates and that a programme identification is enough to start RDS, even with an empty programme name.
- The README generator describes NEXUSWAVE-AUDIO-DSP as what it is now, a first generation prototype measured only in simulation, instead of a skeleton.

### Added

- NEXUSWAVE-UPDATER in the README generator, the catalog, the version lock and the capability matrix.

### Changed

- The banner has the same composition as in the sister ecosystem: the emblem on the left, the name, the group and the technologies.
- The name and e-mail of the author are now in the file headers and in an author section of the README in the eight languages.
- The manifest of this repository states `evidence` and `hardware_bound`.
- The shared validator requires `evidence` and `hardware_bound` in the project manifest.
- The workflows use the newer pinned versions of the actions they call.

## [0.0.1]

- Repository skeleton: manifest, documentation in eight languages, shared checks and CI.
- Technical documentation, brand and README generator: first minimal structure with its tests.
