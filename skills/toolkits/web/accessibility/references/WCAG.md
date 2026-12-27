# WCAG 2.2 Quick Reference

Use this index to select checks by level. Consult the [WCAG 2.2 criteria and definitions](https://www.w3.org/TR/WCAG22/) for exact applicability, exceptions and conformance requirements. The [W3C explanations](https://www.w3.org/WAI/WCAG22/Understanding/) include examples and techniques.

## Success criteria by level

### Level A (minimum)

| Criterion                            | Description                                                                                  |
| ------------------------------------ | -------------------------------------------------------------------------------------------- |
| **1.1.1** Non-text Content           | Match alternatives to purpose. Hide purely decorative content from assistive technology.     |
| **1.2.1** Audio-only/Video-only      | Provide equivalent text for prerecorded audio only, and text or audio for video only.        |
| **1.2.2** Captions                   | Caption prerecorded audio in synchronized media, including meaningful sounds.                |
| **1.2.3** Description or Alternative | Describe prerecorded visuals in audio or provide a complete media alternative.               |
| **1.3.1** Info and Relationships     | Preserve visual structure and relationships programmatically or in text.                     |
| **1.3.2** Meaningful Sequence        | Reading order is logical.                                                                    |
| **1.3.3** Sensory Characteristics    | Instructions don't rely solely on shape, color, size, location, orientation, or sound.       |
| **1.4.1** Use of Color               | Color is not the only visual means of conveying information.                                 |
| **1.4.2** Audio Control              | For autoplay audio over 3 seconds, offer pause, stop or independent volume control.          |
| **2.1.1** Keyboard                   | Provide keyboard access unless the function inherently depends on the movement path.         |
| **2.1.2** No Keyboard Trap           | Keyboard focus can be moved away from any component.                                         |
| **2.1.4** Character Key Shortcuts    | Let users disable or remap character shortcuts, or limit them to the focused control.        |
| **2.2.1** Timing Adjustable          | Allow disabling, adjusting or extending content time limits unless exempt.                   |
| **2.2.2** Pause, Stop, Hide          | Control nonessential automatic motion and updates alongside other content.                   |
| **2.3.1** Three Flashes              | Limit flashes to three per second or stay below general and red flash thresholds.            |
| **2.4.1** Bypass Blocks              | Provide a way to bypass blocks repeated across pages.                                        |
| **2.4.2** Page Titled                | Pages have descriptive titles.                                                               |
| **2.4.3** Focus Order                | Focus order preserves meaning.                                                               |
| **2.4.4** Link Purpose               | Link purpose clear from text alone or its programmatically determined context.               |
| **2.5.1** Pointer Gestures           | Offer a simple single-pointer option for multipoint or path-based gestures unless essential. |
| **2.5.2** Pointer Cancellation       | Prefer activation on release. Allow cancellation or undo where required.                     |
| **2.5.3** Label in Name              | Accessible name contains visible label text.                                                 |
| **2.5.4** Motion Actuation           | Offer interface controls for motion input and allow disabling motion response unless exempt. |
| **3.1.1** Language of Page           | Default language specified in HTML.                                                          |
| **3.2.1** On Focus                   | Receiving focus alone causes no change of context.                                           |
| **3.2.2** On Input                   | Warn users in advance if changing a setting will change context.                             |
| **3.2.6** Consistent Help            | Keep repeated help in the same relative order unless users initiate the change.              |
| **3.3.1** Error Identification       | Identify automatically detected errors and describe them in text.                            |
| **3.3.2** Labels or Instructions     | Form inputs have labels or instructions.                                                     |
| **3.3.7** Redundant Entry            | Reuse or offer prior information within the same process unless an exception applies.        |
| **4.1.2** Name, Role, Value          | Expose control names, roles, values and states, including changes, to assistive technology.  |

### Level AA (standard)

| Criterion                                           | Description                                                                                                      |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| **1.2.4** Captions (Live)                           | Caption live audio in synchronized media.                                                                        |
| **1.2.5** Audio Description                         | Describe important prerecorded video information missing from synchronized audio.                                |
| **1.3.4** Orientation                               | Support both orientations unless a particular orientation is essential.                                          |
| **1.3.5** Identify Input Purpose                    | Identify supported input purposes for personal data about the user programmatically.                             |
| **1.4.3** Contrast (Minimum)                        | 4.5:1 for normal text, 3:1 for large text.                                                                       |
| **1.4.4** Resize Text                               | Resize text to 200% without losing content or functionality, except captions and images of text.                 |
| **1.4.5** Images of Text                            | Use real text where possible unless the image is essential or customizable.                                      |
| **1.4.10** Reflow                                   | Avoid two-axis scrolling at 320 CSS px width or 256 CSS px height unless layout requires it.                     |
| **1.4.11** Non-text Contrast                        | Required control, state and graphic cues reach 3:1 against adjacent colors unless exempt.                        |
| **1.4.12** Text Spacing                             | Keep content and functionality with line, paragraph, letter and word spacing overrides.                          |
| **1.4.13** Content on Hover/Focus                   | Check dismissal, pointer access and persistence of author-controlled popups where applicable.                    |
| **2.4.5** Multiple Ways                             | Provide multiple ways to locate pages except steps in or results of a process.                                   |
| **2.4.6** Headings and Labels                       | Headings and labels are descriptive.                                                                             |
| **2.4.7** Focus Visible                             | Focus indicator is visible.                                                                                      |
| **2.4.11** Focus Not Obscured (Minimum)             | Focused element is not entirely hidden by author-created content.                                                |
| **2.5.7** Dragging Movements                        | Offer a single-pointer option without dragging unless essential or browser-controlled.                           |
| **2.5.8** Target Size (Minimum)                     | Interactive targets are at least 24×24 CSS pixels (with exceptions).                                             |
| **3.1.2** Language of Parts                         | Language changes are marked.                                                                                     |
| **3.2.3** Consistent Navigation                     | Preserve the relative order of repeated navigation unless changed by the user.                                   |
| **3.2.4** Consistent Identification                 | Identify components that have the same function consistently across pages.                                       |
| **3.3.3** Error Suggestion                          | Offer known corrections unless doing so compromises security or purpose.                                         |
| **3.3.4** Error Prevention (Legal, Financial, Data) | Allow reversal, correction or review and confirmation for covered transactions, data changes and test responses. |
| **3.3.8** Accessible Authentication (Minimum)       | Avoid cognitive tests or provide assistance. Object and personal content exceptions apply.                       |
| **4.1.3** Status Messages                           | Expose status updates to assistive technology without requiring focus.                                           |

### Level AAA (enhanced)

| Criterion                                      | Description                                                                                                         |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| **1.2.6** Sign Language (Prerecorded)          | Provide sign language for prerecorded audio in synchronized media.                                                  |
| **1.2.7** Extended Audio Description           | Extend pauses when needed to describe important prerecorded visuals.                                                |
| **1.2.8** Media Alternative (Prerecorded)      | Provide equivalent text for prerecorded synchronized media and video-only content.                                  |
| **1.2.9** Audio-only (Live)                    | Provide an equivalent time-based alternative for live audio-only content.                                           |
| **1.3.6** Identify Purpose                     | Expose the purpose of interface components, icons and regions programmatically.                                     |
| **1.4.6** Contrast (Enhanced)                  | 7:1 for normal text, 4.5:1 for large text.                                                                          |
| **1.4.7** Low or No Background Audio           | For applicable recorded speech, remove background audio, allow muting it or meet the 20 dB rule.                    |
| **1.4.8** Visual Presentation                  | Allow control of colors, width, alignment, spacing and resizing of text blocks.                                     |
| **1.4.9** Images of Text (No Exception)        | Reserve images of text for decoration or essential presentation.                                                    |
| **2.1.3** Keyboard (No Exception)              | All functionality keyboard accessible.                                                                              |
| **2.2.3** No Timing                            | Avoid timing constraints except for live events and noninteractive synchronized media.                              |
| **2.2.4** Interruptions                        | Allow postponing or suppressing interruptions except emergencies.                                                   |
| **2.2.5** Re-authenticating                    | Data preserved on re-authentication.                                                                                |
| **2.2.6** Timeouts                             | Warn about inactivity limits risking data loss unless data is kept for over 20 hours.                               |
| **2.3.2** Three Flashes                        | No more than three flashes in any one-second period.                                                                |
| **2.3.3** Animation from Interactions          | Allow disabling interaction-triggered motion animation unless essential.                                            |
| **2.4.8** Location                             | User location within site is available.                                                                             |
| **2.4.9** Link Purpose (Link Only)             | Link purpose clear from link text alone.                                                                            |
| **2.4.10** Section Headings                    | Sections have headings.                                                                                             |
| **2.4.12** Focus Not Obscured (Enhanced)       | No part of the focused element is hidden by author-created content.                                                 |
| **2.4.13** Focus Appearance                    | Indicator area at least a 2 CSS px perimeter with 3:1 change at the same pixels unless exempt.                      |
| **2.5.5** Target Size (Enhanced)               | Provide 44 × 44 CSS pixel targets unless exempt. No spacing exception at AAA.                                       |
| **2.5.6** Concurrent Input Mechanisms          | Support available input modes unless restrictions are essential or needed for security or to respect user settings. |
| **3.1.3** Unusual Words                        | Definitions available for unusual words.                                                                            |
| **3.1.4** Abbreviations                        | Abbreviations expanded.                                                                                             |
| **3.1.5** Reading Level                        | Provide supplemental or simpler content above lower secondary reading level.                                        |
| **3.1.6** Pronunciation                        | Pronunciation available where needed.                                                                               |
| **3.2.5** Change on Request                    | Allow changes of context only on request or provide a way to disable them.                                          |
| **3.3.5** Help                                 | Context-sensitive help available.                                                                                   |
| **3.3.6** Error Prevention (All)               | Allow reversal, error checking with correction or review and confirmation for user submissions.                     |
| **3.3.9** Accessible Authentication (Enhanced) | Offer a cognitive-test-free option or aid completion. Recognition alone no longer qualifies.                        |

## Implementation examples

See [accessibility code patterns](A11Y-PATTERNS.md) for focus, forms, pointer alternatives, tabs and live feedback. Use native links for navigation and buttons for actions. Give links meaningful text and identify the current page where relevant.

```html
<nav aria-label="Account">
  <a href="#orders" aria-current="location">Order history</a>
  <a href="#addresses">Delivery addresses</a>
</nav>
```

## What changed from 2.1 to 2.2

| Change      | Criterion                                  | Level |
| ----------- | ------------------------------------------ | ----- |
| **Removed** | 4.1.1 Parsing                              | A     |
| **Added**   | 2.4.11 Focus Not Obscured (Minimum)        | AA    |
| **Added**   | 2.4.12 Focus Not Obscured (Enhanced)       | AAA   |
| **Added**   | 2.4.13 Focus Appearance                    | AAA   |
| **Added**   | 2.5.7 Dragging Movements                   | AA    |
| **Added**   | 2.5.8 Target Size (Minimum)                | AA    |
| **Added**   | 3.2.6 Consistent Help                      | A     |
| **Added**   | 3.3.7 Redundant Entry                      | A     |
| **Added**   | 3.3.8 Accessible Authentication (Minimum)  | AA    |
| **Added**   | 3.3.9 Accessible Authentication (Enhanced) | AAA   |

## Testing tools

| Tool                     | Type                    | URL                                                      |
| ------------------------ | ----------------------- | -------------------------------------------------------- |
| axe DevTools             | Browser extension       | [deque.com/axe](https://www.deque.com/axe/)              |
| WAVE                     | Browser extension       | [wave.webaim.org](https://wave.webaim.org/)              |
| Lighthouse               | Built into Chrome       | DevTools → Lighthouse                                    |
| NVDA                     | Screen reader (Windows) | [nvaccess.org](https://www.nvaccess.org/)                |
| VoiceOver                | Screen reader (Mac)     | Built into macOS                                         |
| Colour Contrast Analyser | Desktop app             | [tpgi.com](https://www.tpgi.com/color-contrast-checker/) |

## Sources

- [WCAG 2.2 W3C Recommendation](https://www.w3.org/TR/WCAG22/)
- [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/)
- [What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
