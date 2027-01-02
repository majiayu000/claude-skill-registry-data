---
name: mobile-design-systems
description: Use when designing, implementing, reviewing, or auditing mobile app UI/UX for iOS, Android, Flutter, React Native/Expo, or KMP — especially native look-and-feel, design tokens, dark mode, Liquid Glass, Material 3, motion, accessibility, anti-slop audits, or making an app feel truly mobile instead of a mobile-web clone. Do not use for SwiftUI implementation details — use `swiftui-expert`; do not use for Compose implementation details — use `compose-expert`; do not use for generic web design — use `frontend-ui-expert`.
personas:
  - UX
  - MOBILE
triggers:
  - mobile design
  - mobile ui
  - mobile ux
  - ios design
  - android design
  - liquid glass
  - material 3
  - mobile design tokens
  - dark mode
  - anti slop
  - native feel
  - mobile audit
tech_stack:
  - swiftui
  - jetpack-compose
  - flutter
  - react-native
  - expo
---

# Mobile Design Systems

## Objective

Design mobile interfaces that feel native, calm, accessible, and intentional on each platform. Do not merely copy web layouts onto a phone. Establish or adopt a design system first, then implement screens against platform conventions.

## Required workflow

1. **Detect the platform posture before UI code.** Classify the product as:
   - `native-first`: platform conventions win when iOS and Android differ.
   - `shared-brand`: one brand system with platform-correct controls and motion.
   - `cross-platform-uniform`: shared visual language is the product requirement.
   Record the choice in the project docs before creating a new design language.
2. **Adopt before inventing.** Locate the existing theme/token layer (`src/theme`, `lib/config/theme`, `Theme.swift`, `ui/theme`, design-system package). Extend that system. Never add a parallel palette, spacing scale, or typography ramp.
3. **Audit against native slop.** Run the checks in `references/anti-slop.md` before writing new UI and before accepting a generated/mobile-web-looking screen.
4. **Design all four states.** Every data screen needs loading, error, empty, and content. Loading is not empty; refresh errors coexist with cached content.
5. **Respect platform physics and chrome.** Use the iOS and Android references instead of inventing shared behavior. Glass, shadows, sheets, tabs, headers, back behavior, target sizes, and motion are platform decisions.
6. **Ship reduced-motion and dark-mode variants with the feature.** They are part of the design, not a cleanup task.
7. **Verify on device.** Judge animation, haptics, safe areas, text scaling, and one-handed reach on release builds on the slowest supported devices, not only in a desktop preview.

## Non-negotiable rules

- Touch targets: 44x44 pt minimum on iOS, 48x48 dp minimum on Android/Flutter/Material.
- Never use emoji as a substitute for iconography. Use SF Symbols, Material Symbols, or a deliberate icon set.
- Never use `alert()`/platform alert for ordinary confirmations; design contextual inline or sheet-based confirmation.
- Never use hover-dependent affordances on touch. Use pressed states, not cursor hover.
- Use `Pressable`/platform-native controls with pressed feedback; do not use opacity-only squish as the sole interaction language.
- Text must scale. Test at least 200% text scaling / largest accessibility sizes where feasible.
- Support light and dark themes together. Do not hardcode white/black surfaces.
- Respect safe areas and edge-to-edge system insets. Never draw critical controls under system bars, gesture areas, keyboard, notch, or home indicator.
- Keep animation frequency proportional to action frequency. Controls used dozens or hundreds of times per day should respond quickly and quietly; reserve dramatic motion for rare hero moments.
- Use platform-native navigation and sheet behavior instead of hand-rolled headers, fake modals, and counterfeit glass.

## Reference router

| Need | Read |
|---|---|
| Anti-pattern audit / generated-app smell | `references/anti-slop.md` |
| Token-system audit and migration | `references/audit.md` |
| iOS HIG, Liquid Glass, type, chrome | `references/ios.md` |
| Android Material 3 Expressive, edge-to-edge, predictive back | `references/android.md` |
| Motion tokens, springs, reduced motion, per-stack spellings | `references/motion.md` |

## Review checklist

- [ ] Platform posture is explicit and the implementation matches it.
- [ ] Colors, typography, spacing, radii, elevation, and motion come from tokens or platform semantic values.
- [ ] Existing tokens were adopted; no duplicate theme system was introduced.
- [ ] Light and dark modes are both designed and tested.
- [ ] Loading, error, empty, and content states are all designed.
- [ ] No native-slop pattern remains unchallenged.
- [ ] Primary actions are reachable and distinguishable; destructive actions are visually and semantically clear.
- [ ] Reduced-motion behavior exists and does not remove essential feedback.
- [ ] Keyboard behavior, safe areas, dynamic type/text scaling, and RTL are tested where applicable.
- [ ] The UI was evaluated on a physical device or a high-fidelity release-build simulator/emulator.

## Cross-references

- SwiftUI implementation: `swiftui-expert`
- Jetpack Compose implementation: `compose-expert`
- Expo/React Native implementation: `react-native-expo-expert`
- Flutter implementation: `flutter-design`
