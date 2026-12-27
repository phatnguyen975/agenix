# Component Specifications

Adapt these examples to the product. Treat sizes as starting points and allow controls to grow with text and zoom. Use [semantic roles](semantic-tokens.md) for colors and document [combined states](states-and-variants.md#combined-states), content limits, keyboard interaction and behavior at narrow widths.

## Button

Use a native button for actions and a link for navigation. Give icon-only buttons an accessible name.

### Variants

| Variant     | Background  | Text                   | Border | Use Case            |
| ----------- | ----------- | ---------------------- | ------ | ------------------- |
| default     | primary     | primary-foreground     | none   | Primary actions     |
| secondary   | secondary   | secondary-foreground   | none   | Secondary actions   |
| outline     | transparent | foreground             | border | Tertiary actions    |
| ghost       | transparent | foreground             | none   | Subtle actions      |
| text        | transparent | foreground             | none   | Low-emphasis action |
| destructive | destructive | destructive-foreground | none   | Dangerous actions   |

### Sizes

| Size    | Min Height | Padding X | Padding Y | Font Size | Icon Size |
| ------- | ---------- | --------- | --------- | --------- | --------- |
| sm      | 32px       | 12px      | 6px       | 14px      | 16px      |
| default | 40px       | 16px      | 8px       | 14px      | 18px      |
| lg      | 48px       | 24px      | 12px      | 16px      | 20px      |
| icon    | 40px       | 0         | 0         | -         | 18px      |

### States

Use the [primary action matrix](../SKILL.md#component-specifications). Define separate hover, pressed and focus treatments for each additional variant.

### Anatomy

```
┌─────────────────────────────────────┐
│  [icon]  Label text  [icon]         │
└─────────────────────────────────────┘
     ↑                     ↑
  leading icon         trailing icon
```

## Input

Choose the appropriate native control for each field. The size and state examples below apply to text inputs.

### Variants

| Variant  | Description         |
| -------- | ------------------- |
| default  | Standard text input |
| textarea | Multi-line text     |
| select   | Dropdown selection  |
| checkbox | Boolean toggle      |
| radio    | Single selection    |
| switch   | Toggle switch       |

### Sizes

| Size    | Min Height | Padding   | Font Size |
| ------- | ---------- | --------- | --------- |
| sm      | 32px       | 8px 12px  | 14px      |
| default | 40px       | 8px 12px  | 14px      |
| lg      | 48px       | 12px 16px | 16px      |

### States

| State    | Border | Background | Focus indicator     |
| -------- | ------ | ---------- | ------------------- |
| default  | input  | background | none                |
| hover    | input  | background | retain if focused   |
| focus    | ring   | background | ring                |
| error    | error  | background | retain if focused   |
| disabled | border | muted      | retain if focusable |

### Anatomy

```
Visible label
┌─────────────────────────────────────┐
│ [icon] Placeholder/Value   [action] │
└─────────────────────────────────────┘
Helper text or error message
```

## Card

Use a descriptive link for navigation. Keep additional actions separate from that link.

### Variants

| Variant     | Shadow | Border | Use Case          |
| ----------- | ------ | ------ | ----------------- |
| default     | sm     | 1px    | Standard card     |
| elevated    | lg     | none   | Prominent content |
| outline     | none   | 1px    | Subtle container  |
| interactive | sm→md  | 1px    | Clickable card    |

### Anatomy

```
┌─────────────────────────────────────┐
│ Card Header                         │
│   Title                             │
│   Description                       │
├─────────────────────────────────────┤
│ Card Content                        │
│   Main content area                 │
│                                     │
├─────────────────────────────────────┤
│ Card Footer                         │
│   Actions                           │
└─────────────────────────────────────┘
```

### Spacing

| Area    | Padding     |
| ------- | ----------- |
| header  | 24px 24px 0 |
| content | 24px        |
| footer  | 0 24px 24px |
| gap     | 16px        |

## Badge

### Variants

| Variant     | Background  | Text                   |
| ----------- | ----------- | ---------------------- |
| default     | primary     | primary-foreground     |
| secondary   | secondary   | secondary-foreground   |
| outline     | transparent | foreground             |
| destructive | destructive | destructive-foreground |
| success     | success     | success-foreground     |
| warning     | warning     | warning-foreground     |

### Sizes

| Size    | Padding  | Font Size | Min Height |
| ------- | -------- | --------- | ---------- |
| sm      | 4px 8px  | 11px      | 20px       |
| default | 4px 10px | 12px      | 24px       |
| lg      | 6px 12px | 14px      | 28px       |

## Alert

Use visible text to identify the status. Reserve assertive announcements for urgent changes. Pair each surface with its foreground and check both themes.

### Variants

| Variant     | Icon    | Background  | Text                   |
| ----------- | ------- | ----------- | ---------------------- |
| default     | info    | background  | foreground             |
| destructive | alert   | destructive | destructive-foreground |
| success     | check   | success     | success-foreground     |
| warning     | warning | warning     | warning-foreground     |

### Anatomy

```
┌─────────────────────────────────────┐
│ [icon]  Title                    [×]│
│         Description text            │
└─────────────────────────────────────┘
```

## Dialog

For a modal, name the dialog, move focus inside, prevent background interaction and support keyboard dismissal. Restore focus to the opener or the next logical step.

### Sizes

| Size    | Max Width         | Use Case              |
| ------- | ----------------- | --------------------- |
| sm      | 384px             | Simple confirmations  |
| default | 512px             | Standard dialogs      |
| lg      | 640px             | Complex forms         |
| xl      | 768px             | Data-heavy dialogs    |
| full    | calc(100% - 32px) | Full-screen on mobile |

### Anatomy

```
┌───────────────────────────────────────┐
│ Dialog Header                      [×]│
│   Title                               │
│   Description                         │
├───────────────────────────────────────┤
│ Dialog Content                        │
│   Scrollable if needed                │
│                                       │
├───────────────────────────────────────┤
│ Dialog Footer                         │
│                     [Cancel] [Confirm]│
└───────────────────────────────────────┘
```

## Table

Associate headers with cells, preserve row context at narrow widths and expose selection programmatically. Resolve these illustrative light colors through the theme.

### Row States

| State    | Background    | Use Case     |
| -------- | ------------- | ------------ |
| default  | white         | Normal row   |
| hover    | gray-50       | Mouse over   |
| selected | primary/10%   | Selected row |
| striped  | gray-50/white | Alternating  |

### Cell Alignment

| Content Type | Alignment |
| ------------ | --------- |
| Text         | Start     |
| Numbers      | End       |
| Status/Badge | Center    |
| Actions      | End       |

### Spacing

| Element                  | Value     |
| ------------------------ | --------- |
| cell padding             | 12px 16px |
| header padding           | 12px 16px |
| row height (compact)     | 40px      |
| row height (default)     | 48px      |
| row height (comfortable) | 56px      |
