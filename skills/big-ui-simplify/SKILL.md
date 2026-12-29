---
name: big-ui-simplify
description: Simplify cluttered UI down to its core components by cutting chrome, merging related features, replacing text with inline standard icons, and removing classic AI design anti-patterns. Use when asked to declutter, simplify, tighten, or de-slop a page or interface.
disable-model-invocation: true
---

Reduce a UI to its _core_ components by subtraction and consolidation while keeping its focal visual and workflows intact.

## Steps

1. **Identify the target UI and viewports.** State the exact webpage, route, component, or UI section and the expected viewports (desktop, tablet, phone, or a subset). If either is missing, ask the user first and stop before inspecting or grilling.
   - Done when the target UI and expected viewports are explicitly stated.

2. **Audit the target UI.** Open it across the stated viewports (light and dark if themed) and classify every visible element:
   - **Core**: title, focal visual, essential controls, and needed state.
   - **Mergeable**: overlapping controls, split panels, or repeated actions belonging together.
   - **Chrome**: redundant headings, kickers, fluff ledes, duplicate headers, competing CTAs, filler widgets, shortcut footers, and excess wrappers or borders.
   - **Bigger feature**: distinct behavior, navigation, or stored state whose removal or simplification could surprise the user.
   - Done when every visible element is classified with its backing code checked.

3. **Grill before cutting bigger features.** If any element is a bigger feature, invoke `grilling` on those proposed changes before editing.
   - Done when each bigger feature is confirmed to keep, merge, simplify, or remove.

4. **Simplify in one pass.** Keep core elements intact, then:
   - Cut classified chrome and any dead props, refs, imports, or styles.
   - Merge related features and controls.
   - Replace verbose labels and hints with standard icons (`aria-label` and `title` preserved).
   - Inline related icons and secondary actions beside what they act on.
   - Explore the target UI for other simplifications beyond these patterns.
   - Done when all approved changes are applied and the build typechecks cleanly.

5. **Verify.** Run repo checks/build and inspect screenshots for each stated viewport (light and dark if themed).
   - Done when checks pass and screenshots show clear hierarchy, accessible icons, clean contrast, intact core behavior, and zero overflow.
