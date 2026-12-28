# Canvas Design System

Use these principles for visual assets and adapt hierarchy, rhythm, and spacing to web interfaces. For product UI, preserve readable labels, required content, and interaction states.

## Design Philosophy Approach

Start with the visual intent, then translate it into a composition.

### Phase 1: Design Direction

Define a visual direction that fits the audience, subject, and medium. Consider the following elements.

- Visual expression over text
- Spatial communication
- Artistic interpretation
- Minimal words as visual accent

**Composition decisions**

- Space and form principles
- Color and material approach
- Scale and rhythm guidance
- Composition and balance rules
- Visual hierarchy system

### Phase 2: Visual Expression

Build the composition around a clear focal point. Let imagery carry the message where appropriate and retain the text needed for comprehension.

## Core Principles

### 1. Visual Communication First

Guide attention through the following elements.

- Color zones and fields
- Geometric precision
- Spatial relationships
- Visual weight and tension
- Form and structure

### 2. Minimal Text Integration

Keep essential text readable at the intended viewing size. Use scale, weight, and alignment to distinguish headings, captions, and supporting details.

### 3. Expert Craftsmanship

Check optical alignment, consistent stroke weights, spacing, and legibility at final size.

### 4. Systematic Patterns

Choose patterns that support the subject.

- Repeating patterns
- Perfect shapes
- Dense accumulation of marks
- Layered elements
- Patient repetition rewards sustained viewing

## Design Movement Examples

### Concrete Poetry

**Philosophy:** Communication through monumental form and bold geometry.

**Expression:**

- Massive color blocks
- Sculptural typography (huge words, tiny labels)
- Brutalist spatial divisions
- Polish poster energy meets Le Corbusier
- Ideas through visual weight and spatial tension
- Text as rare, powerful gesture

### Chromatic Language

**Philosophy:** Color as primary information system.

**Expression:**

- Geometric precision
- Color zones create meaning
- Typography minimal - small sans-serif labels
- Josef Albers' interaction meets data visualization
- Information encoded spatially and chromatically
- Labels and shapes reinforce color cues

### Analog Meditation

**Philosophy:** Quiet visual contemplation through texture and breathing room.

**Expression:**

- Paper grain, ink bleeds
- Vast negative space
- Photography and illustration dominate
- Typography whispered (small, restrained)
- Japanese photobook aesthetic
- Images breathe across pages
- Text appears sparingly - short phrases only

### Organic Systems

**Philosophy:** Natural clustering and modular growth patterns.

**Expression:**

- Rounded forms
- Organic arrangements
- Color from nature through architecture
- Information through visual diagrams
- Spatial relationships and iconography
- Text only for key labels floating in space
- Composition tells story through spatial orchestration

### Geometric Silence

**Philosophy:** Pure order and restraint.

**Expression:**

- Grid-based precision
- Bold photography or stark graphics
- Dramatic negative space
- Typography precise but minimal
- Small essential text, large quiet zones
- Swiss formalism meets Brutalist material honesty
- Structure communicates, not words
- Consistent grid alignment

## Implementation Guidelines

### Subtle Reference Integration

Use references to inform choices such as rhythm, proportion, or texture. Adapt these choices to the brief and develop an original composition.

### Color Approach

**Intentional palette:**

- Limited palette suited to the brief
- Cohesive system
- Purposeful relationships
- OKLCH color space for adjusting lightness and chroma
- Each shade carries meaning

**Example palette:**

```css
:root {
  --color-primary: oklch(0.55 0.22 264);
  --color-accent: oklch(0.75 0.18 45);
  --color-neutral: oklch(0.9 0.02 264);
  --color-dark: oklch(0.25 0.15 264);
}
```

### Typography System

Choose typefaces for legibility, language coverage, and the intended medium. Use lighter weights only where size and contrast allow.

For canvas work, check the bundled [font collection](../canvas-fonts/) and the matching license for each family. Keep the project's established fonts for interface work.

### Composition Rules

**Systematic approach:**

- Repeating patterns establish rhythm
- Perfect geometric shapes
- Clinical typography
- Reference markers suggest imaginary discipline
- Dense accumulation builds meaning
- Layered patterns reward attention

**Spacing discipline:**

- Align related elements and maintain consistent margins
- Keep essential content inside safe areas
- Check that intentional overlaps preserve legibility

### Canvas Boundaries

**Technical specs:**

- Match dimensions, resolution, and format to the requested medium
- Check margins and intended crops at export size

## Multi-Page Design Systems

When creating multiple pages:

### Approach

- Treat first page as single page in coffee table book
- Create more pages along same philosophy
- Distinctly different but cohesive
- Pages tell story tastefully
- Full creative freedom

### Consistency Elements

- Shared color palette
- Consistent typography system
- Related compositional approach
- Visual language continuity
- Philosophical thread throughout

### Variation Strategy

- Unique twist per page
- Different focal points
- Varied spatial arrangements
- Complementary patterns
- Progressive visual narrative

## Refinement and Verification

- [ ] The focal point and reading order are clear at the intended size.
- [ ] Labels remain legible, including over images.
- [ ] Essential information has a cue in addition to color.
- [ ] Spacing, alignment, and margins are consistent.
- [ ] Text and images are free of unintended clipping or overlap.
- [ ] Exported files preserve the intended typefaces, colors, and dimensions.

Deliver only the requested output. For visual assets, use PNG for raster images or PDF for print and multi-page work when appropriate. Include a design rationale only when requested.

## Use Cases

Apply canvas design for:

- Brand identity systems
- Poster designs
- Visual manifestos
- Design system documentation
- Art pieces and compositions
- Conceptual visual frameworks
- Editorial design
- Exhibition materials
- Coffee table books
- Design philosophy demonstrations
