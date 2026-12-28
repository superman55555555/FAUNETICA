# Using FAUNETICA from a Phone

FAUNETICA is currently a source-code and research repository, not a mobile app. This guide separates tasks that are practical on a phone from tasks that still need a computer or cloud runtime.

## What works well on a phone

A modern mobile browser can be used to:

- Read the project and research documentation.
- Browse source files, commits, issues, and pull requests on GitHub.
- Review GitHub Actions results and download text reports.
- Open and comment on issues or pull requests.
- Make small documentation edits through GitHub's web interface.
- Use Notion to read project decisions and update planning notes.

For longer edits, comparing multiple files, or reviewing large diffs, a computer is still more comfortable.

## What is not currently supported as a mobile product

- There is no FAUNETICA Android or iOS application.
- There is no responsive FAUNETICA web dashboard or installable PWA.
- RodentAI is a Python command-line package, not an on-device mobile app.
- Android and iOS are not currently part of the automated compatibility matrix.
- Local execution of the full RodentAI workflow on Android/iOS is untested and unsupported.

Do not interpret the desktop CI matrix as proof of Android compatibility.

## RodentAI: phone, cloud, and desktop

| Task | Phone | Cloud runtime | Desktop |
|---|---|---|---|
| Read docs and inspect GitHub | Good | Good | Good |
| Review CI and issues | Good | Good | Good |
| Edit a small Markdown file | Possible | Possible | Best |
| Audit a real dataset | Not verified locally | Suitable if storage and runtime are configured | Supported Python workflow |
| Train or evaluate a model | Not recommended locally | Recommended when a suitable accelerator is available | Depends on hardware |
| Inspect many images and annotations | Awkward | Possible | Best |

A hosted notebook can be a practical way to launch Python workloads from a phone, but the notebook interface, file uploads, storage permissions, runtime availability, and compute limits belong to that hosted service. FAUNETICA does not currently provide a dedicated mobile training interface.

## Mobile-first engineering requirements

If FAUNETICA later adds a web interface, it should be tested at narrow viewport widths and with touch input. At minimum:

- No horizontal page scrolling at 320 CSS pixels, except intentionally scrollable data tables or viewers.
- Controls have comfortable touch targets (aim for at least 44 by 44 CSS pixels).
- Text remains readable without pinch-zoom.
- Navigation collapses cleanly on narrow screens.
- Forms work with the Android/iOS on-screen keyboard.
- Upload progress, validation errors, and long-running task states are visible.
- The interface remains usable in portrait and landscape.
- Accessibility checks cover keyboard navigation, labels, contrast, and screen-reader semantics.
- Responsive behavior is checked in real mobile browsers, not inferred from desktop screenshots.

## Current support statement

**Mobile access to repository information: supported through GitHub and Notion's mobile interfaces.**

**Running RodentAI directly on Android/iOS: not verified.**

**A dedicated FAUNETICA mobile app or responsive web dashboard: not implemented.**

This statement should change only after a real implementation and device/browser checks exist.
