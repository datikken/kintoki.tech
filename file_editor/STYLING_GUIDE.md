# File Editor Tailwind Styling - Quick Reference Guide

## 📱 Responsive Breakpoints

```
Mobile    (< 640px)   : Single column, full-width
Tablet    (640px+)    : Two columns, optimized spacing  
Desktop   (1024px+)   : Full featured layout, wide content
```

## 🎯 Key UI Components

### Browser Page Layout

```
┌─────────────────────────────────────────────────┐
│  📂 System Files                      [⬆ Back] │  ← Header
├─────────────────────────────────────────────────┤
│ Create New                                      │
│ ┌──────────────────┐  ┌──────────────────────┐  │
│ │ Filename...      │  │ ➕ Create File     │  │  ← Create Form
│ └──────────────────┘  └──────────────────────┘  │
│ ┌──────────────────┐  ┌──────────────────────┐  │
│ │ Folder name...   │  │ 📁 Create Folder   │  │
│ └──────────────────┘  └──────────────────────┘  │
├─────────────────────────────────────────────────┤
│ Files Table (responsive scrolling on mobile)    │
│ ┌─────────────────────────────────────────────┐ │
│ │ 📂 Folder    │ Folder │ — │ [✏️][♻️][🗑️]│ │
│ │ 📄 File.txt  │ File   │...│ [✏️][♻️][🗑️]│ │
│ └─────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

### Edit Page Layout

```
┌─────────────────────────────────────────────────┐
│  📝 Edit File               [♻️ Rename] [🗑️ Del] │  ← Header
│  file.txt                                       │
├─────────────────────────────────────────────────┤
│  [💾 Save] [← Back]              ✅ Saved!     │  ← Toolbar
├─────────────────────────────────────────────────┤
│                                                 │
│  Code Editor Area (Monospace)                   │
│  Responsive height, full-width textarea         │
│                                                 │
├─────────────────────────────────────────────────┤
│  150 characters • 25 lines                      │  ← Status Bar
└─────────────────────────────────────────────────┘
```

## 🎨 Color Palette

| Use Case | Color | Hex | Tailwind Class |
|----------|-------|-----|----------------|
| Primary Actions | Blue | #3B82F6 | `bg-blue-500 hover:bg-blue-600` |
| Create Operations | Green | #10B981 | `bg-green-500 hover:bg-green-600` |
| Delete Operations | Red | #EF4444 | `bg-red-500 hover:bg-red-600` |
| Rename Operations | Amber | #F59E0B | `bg-amber-500 hover:bg-amber-600` |
| Secondary Text | Gray-600 | #4B5563 | `text-gray-600` |
| Backgrounds | Gray-50 | #F9FAFB | `bg-gray-50` |
| Hover Backgrounds | Gray-100 | #F3F4F6 | `hover:bg-gray-100` |

## 🔘 Button Styles

```html
<!-- Primary Button (Blue) -->
<button class="px-4 py-2 bg-blue-500 hover:bg-blue-600 text-white font-medium rounded-lg transition duration-200">
  Action
</button>

<!-- Success Button (Green) -->
<button class="px-4 py-2 bg-green-500 hover:bg-green-600 text-white font-medium rounded-lg transition duration-200">
  Create
</button>

<!-- Danger Button (Red) -->
<button class="px-4 py-2 bg-red-500 hover:bg-red-600 text-white font-medium rounded-lg transition duration-200">
  Delete
</button>

<!-- Secondary Button (Gray) -->
<button class="px-4 py-2 bg-gray-500 hover:bg-gray-600 text-white font-medium rounded-lg transition duration-200">
  Secondary
</button>
```

## 📝 Form Elements

```html
<!-- Text Input -->
<input type="text" placeholder="Enter text..."
  class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent">

<!-- Search Input -->
<input type="text" placeholder="Search..."
  class="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500">

<!-- File Input -->
<input type="file"
  class="block w-full text-sm text-gray-900 border border-gray-300 rounded-lg cursor-pointer">
```

## 📊 Table Styling

```html
<table class="w-full">
  <thead>
    <tr class="bg-gray-100 border-b border-gray-200">
      <th class="px-6 py-3 text-left text-sm font-semibold text-gray-900">Column</th>
    </tr>
  </thead>
  <tbody class="divide-y divide-gray-200">
    <tr class="hover:bg-gray-50 transition duration-150">
      <td class="px-6 py-4 text-sm text-gray-900">Data</td>
    </tr>
  </tbody>
</table>
```

## 🎭 Modal Dialog

```html
<!-- Modal Container -->
<div id="modal" class="hidden fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
  <!-- Modal Content -->
  <div class="bg-white rounded-lg shadow-lg p-6 w-full max-w-md">
    <h3 class="text-xl font-bold text-gray-900 mb-4">Title</h3>
    <div class="space-y-4">
      <!-- Content -->
    </div>
    <div class="flex gap-3 justify-end">
      <button class="px-4 py-2 bg-gray-200 text-gray-800 rounded-lg">Cancel</button>
      <button class="px-4 py-2 bg-blue-500 text-white rounded-lg">Confirm</button>
    </div>
  </div>
</div>
```

## 🚀 Responsive Grid

```html
<!-- 1 column on mobile, 2 on tablet/desktop -->
<div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
  <div>Item 1</div>
  <div>Item 2</div>
</div>

<!-- Flexible wrap (responsive action buttons) -->
<div class="flex flex-wrap gap-2">
  <button>Action 1</button>
  <button>Action 2</button>
</div>
```

## 🎯 Utility Classes Reference

| Property | Mobile | Tablet | Desktop |
|----------|--------|--------|---------|
| Padding | `px-4 py-2` | `px-6 py-3` | `px-8 py-4` |
| Gap | `gap-2` | `gap-3` | `gap-4` |
| Font Size | `text-sm` | `text-base` | `text-lg` |
| Width | `w-full` | `w-full` | `max-w-7xl` |

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` / `Cmd+S` | Save file (edit page) |
| `Escape` | Close modal dialog |
| `Tab` | Focus navigation |
| `Enter` | Submit form in modal |

## 🎬 Animations & Transitions

```html
<!-- Smooth color transition -->
<button class="bg-blue-500 hover:bg-blue-600 transition duration-200">Hover me</button>

<!-- Fade in/out -->
<div class="opacity-0 hover:opacity-100 transition duration-300">Content</div>

<!-- Scale animation -->
<div class="scale-100 hover:scale-105 transition duration-200">Scale me</div>
```

## 📱 Mobile-First Responsive Pattern

```html
<!-- Hidden on mobile, visible on tablet+ -->
<div class="hidden sm:flex">Desktop view</div>

<!-- Full width on mobile, constrained on desktop -->
<div class="w-full sm:w-auto">Content</div>

<!-- Stack on mobile, row on desktop -->
<div class="flex flex-col sm:flex-row">
  <div>Item 1</div>
  <div>Item 2</div>
</div>
```

## 🔒 Accessibility Classes

```html
<!-- Focus ring for keyboard navigation -->
<button class="focus:outline-none focus:ring-2 focus:ring-blue-500">Focus me</button>

<!-- Screen reader only text -->
<span class="sr-only">Screen readers only</span>

<!-- Clear contrast for text -->
<p class="text-gray-900 dark:text-white">Good contrast</p>
```

## 🧪 Testing Responsive Design

Use browser DevTools to test at different breakpoints:
- **Mobile**: 375px × 667px (iPhone SE)
- **Tablet**: 768px × 1024px (iPad)
- **Desktop**: 1920px × 1080px (Full HD)

Or use Tailwind's responsive classes:
- `mobile:` → custom breakpoint
- `sm:` → 640px
- `md:` → 768px
- `lg:` → 1024px
- `xl:` → 1280px
- `2xl:` → 1536px
