# shadcn/ui Accessibility Patterns

ARIA patterns, keyboard navigation, screen reader support, and accessible component usage.

## Foundation: Radix UI Primitives

Radix-based components provide keyboard handling, focus management, and ARIA semantics. Verify the rendered result after customization. Base UI components may expose different props. The snippets assume the project's component imports and aliases.

## Keyboard Navigation

### Focus Management

**Focus visible states:**

```tsx
<Button className="focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2">
  Accessible Button
</Button>
```

**Skip to content:**

```tsx
<>
  <a
    href="#main-content"
    className="sr-only focus:not-sr-only focus:absolute focus:bg-background focus:text-foreground focus:top-4 focus:left-4 focus:z-50 focus:px-4 focus:py-2"
  >
    Skip to content
  </a>

  <main id="main-content">{/* Content */}</main>
</>
```

### Dialog/Modal Navigation

Radix Dialog traps focus in modal mode by default.

```tsx
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog";

<Dialog>
  <DialogTrigger>Open</DialogTrigger>
  <DialogContent>
    <DialogTitle>Edit profile</DialogTitle>
    <DialogDescription>Update your display name.</DialogDescription>
    <label>
      Display name <input name="displayName" />
    </label>
  </DialogContent>
</Dialog>;
```

Features:

- Focus trapped within dialog
- Esc key closes
- Tab cycles through focusable elements
- Focus returns to trigger on close

### Dropdown/Menu Navigation

```tsx
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";

<DropdownMenu>
  <DropdownMenuTrigger>Open</DropdownMenuTrigger>
  <DropdownMenuContent>
    <DropdownMenuItem>Profile</DropdownMenuItem>
    <DropdownMenuItem>Settings</DropdownMenuItem>
    <DropdownMenuItem>Logout</DropdownMenuItem>
  </DropdownMenuContent>
</DropdownMenu>;
```

Keyboard shortcuts:

- `Space/Enter`: Open menu
- `Arrow Up/Down`: Navigate items
- `Esc`: Close menu
- Verify focus returns to the trigger on dismissal. Avoid relying on `Tab` to dismiss a modal menu.

### Command Palette Navigation

```tsx
<Command label="Search commands">
  <CommandInput placeholder="Search..." />
  <CommandList>
    <CommandGroup heading="Suggestions">
      <CommandItem>Calendar</CommandItem>
      <CommandItem>Search</CommandItem>
    </CommandGroup>
  </CommandList>
</Command>
```

Features:

- Type to filter
- Arrow keys to navigate
- Enter to select
- When the palette is inside a dialog, verify that Escape closes it and restores focus

## Screen Reader Support

### Semantic HTML

Use proper HTML elements:

```tsx
<button type="button">Save</button>;
<nav>
  <a href="/">Home</a>
</nav>;
```

### ARIA Labels

**Label interactive elements:**

```tsx
<Button aria-label="Close dialog">
  <X aria-hidden="true" className="h-4 w-4" />
</Button>
```

**Describe elements:**

```tsx
<>
  <Button aria-describedby="delete-description">Delete Account</Button>
  <p id="delete-description" className="sr-only">
    This action permanently deletes your account and cannot be undone
  </p>
</>
```

### Screen Reader Only Text

Use `sr-only` class for screen reader only content:

```tsx
<Button>
  <Trash className="h-4 w-4" />
  <span className="sr-only">Delete item</span>
</Button>
```

### Live Regions

Mount the live region before updating its content. Use polite announcements for routine status and reserve assertive announcements for urgent errors.

```tsx
<div aria-live="polite" aria-atomic="true">
  {message}
</div>;

<div aria-live="assertive">{error}</div>;
```

Verify that notifications are announced once. Keep important errors visible near the relevant control.

## Form Accessibility

### Labels and Descriptions

**Always label inputs:**

```tsx
import { Label } from "@/components/ui/label";
import { Input } from "@/components/ui/input";

<div>
  <Label htmlFor="email">Email</Label>
  <Input id="email" type="email" />
</div>;
```

**Add descriptions:**

```tsx
<div>
  <Label htmlFor="username">Username</Label>
  <Input id="username" aria-describedby="username-help" />
  <p id="username-help">Your public display name</p>
</div>
```

### Error Handling

Connect each error to its field. After a failed submission, focus the first invalid control or an error summary. Use unique IDs for repeated fields.

```tsx
<div>
  <Label htmlFor="email">Email</Label>
  <Input
    id="email"
    type="email"
    aria-invalid={Boolean(error)}
    aria-describedby={error ? "email-error" : undefined}
  />
  <p id="email-error" aria-live="polite">
    {error}
  </p>
</div>
```

### Required Fields

Indicate required fields:

```tsx
<div>
  <Label htmlFor="name">Name (required)</Label>
  <Input id="name" required />
</div>
```

### Fieldset and Legend

Group related fields:

```tsx
<fieldset>
  <legend className="text-lg font-semibold mb-4">Contact Information</legend>
  <div className="space-y-4">
    <label>
      Email <Input type="email" />
    </label>
    <label>
      Phone <Input type="tel" />
    </label>
  </div>
</fieldset>
```

## Component-Specific Patterns

### Accordion

```tsx
import {
  Accordion,
  AccordionItem,
  AccordionTrigger,
  AccordionContent,
} from "@/components/ui/accordion";

<Accordion type="single" collapsible>
  <AccordionItem value="item-1">
    <AccordionTrigger>
      {/* Includes aria-expanded, aria-controls automatically */}
      Is it accessible?
    </AccordionTrigger>
    <AccordionContent>Yes. Follows WAI-ARIA design pattern.</AccordionContent>
  </AccordionItem>
</Accordion>;
```

### Tabs

```tsx
import { Tabs, TabsList, TabsTrigger, TabsContent } from "@/components/ui/tabs";

<Tabs defaultValue="account">
  <TabsList aria-label="Settings">
    <TabsTrigger value="account">Account</TabsTrigger>
    <TabsTrigger value="password">Password</TabsTrigger>
  </TabsList>
  <TabsContent value="account">
    {/* Hidden unless selected, aria-labelledby links to trigger */}
    Account content
  </TabsContent>
  <TabsContent value="password">Password settings</TabsContent>
</Tabs>;
```

### Select

```tsx
import {
  Select,
  SelectTrigger,
  SelectContent,
  SelectValue,
  SelectItem,
} from "@/components/ui/select";

<Select>
  <SelectTrigger aria-label="Choose theme">
    <SelectValue placeholder="Theme" />
  </SelectTrigger>
  <SelectContent>
    {/* Keyboard navigable, announced to screen readers */}
    <SelectItem value="light">Light</SelectItem>
    <SelectItem value="dark">Dark</SelectItem>
  </SelectContent>
</Select>;
```

### Checkbox

```tsx
import { Checkbox } from "@/components/ui/checkbox";
import { Label } from "@/components/ui/label";

<>
  <div className="flex items-center space-x-2">
    <Checkbox id="terms" aria-describedby="terms-description" />
    <Label htmlFor="terms">Accept terms</Label>
  </div>
  <p id="terms-description" className="text-sm text-muted-foreground">
    You agree to our Terms of Service and Privacy Policy
  </p>
</>;
```

### Alert

```tsx
import { Alert, AlertTitle, AlertDescription } from "@/components/ui/alert";

<Alert role="alert">
  <AlertTitle>Error</AlertTitle>
  <AlertDescription>Your session has expired</AlertDescription>
</Alert>;
```

## Color Contrast

Ensure sufficient contrast between text and background.

**WCAG Requirements:**

- **AA**: 4.5:1 for normal text, 3:1 for large text
- **AAA**: 7:1 for normal text, 4.5:1 for large text

Large text starts at 18pt (24 CSS pixels) or 14pt bold (about 18.7 CSS pixels). Check actual foreground and background pairs in every theme. Required control boundaries and state indicators generally need 3:1 against adjacent colors.

```tsx
<p className="bg-white text-gray-900 dark:bg-gray-950 dark:text-gray-100">
  High contrast in both themes
</p>
```

**Muted text:**

```tsx
// Use semantic muted foreground
<p className="text-muted-foreground">Secondary text</p>
```

## Focus Indicators

Always provide visible focus indicators:

**Default focus ring:**

```tsx
<Button className="focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2">
  Button
</Button>
```

**Custom focus styles:**

```tsx
<a
  href="#"
  className="focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-primary focus-visible:underline"
>
  Link
</a>
```

**Keep focus visible**

```tsx
<button className="focus-visible:ring-2">Save</button>
```

## Motion and Animation

Respect reduced motion preference:

```css
@media (prefers-reduced-motion: reduce) {
  .decorative-motion {
    animation: none;
    transition: none;
  }
}
```

In components:

```tsx
<div className="transition-all motion-reduce:transition-none">
  Respects user preference
</div>
```

## Testing Checklist

- [ ] All interactive elements keyboard accessible
- [ ] Focus indicators visible
- [ ] Screen reader announces all content correctly
- [ ] Form errors announced and associated
- [ ] Color contrast meets WCAG AA
- [ ] Semantic HTML used
- [ ] ARIA labels provided for icon-only buttons
- [ ] Modal/dialog focus trap works
- [ ] Dropdown/select keyboard navigable
- [ ] Live regions announce updates
- [ ] Respects reduced motion preference
- [ ] Works with browser zoom up to 200%
- [ ] Tab order logical
- [ ] Skip links provided for navigation

## Tools

**Testing tools:**

- Lighthouse accessibility audit
- axe DevTools browser extension
- NVDA/JAWS screen readers
- Keyboard-only navigation testing
- Color contrast checkers (Contrast Ratio, WebAIM)

Run automated checks on relevant states, then verify keyboard navigation, announcements, and focus restoration manually.
