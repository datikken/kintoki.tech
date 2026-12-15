# File Editor - Modern Tailwind CSS Application

A professional, responsive file management and editing application built with Django and Tailwind CSS.

## 🌟 Features

### File Management
- ✅ **Browse Files & Folders** - Navigate directory structure with modern interface
- ✅ **Create Files** - Create new text files instantly
- ✅ **Create Folders** - Create new directories
- ✅ **Rename Files/Folders** - Rename via modal dialog
- ✅ **Delete Files/Folders** - Recursive deletion with confirmation
- ✅ **Edit Files** - Full-featured code editor

### User Interface
- ✅ **Modern Design** - Professional Tailwind CSS styling
- ✅ **Fully Responsive** - Mobile, tablet, and desktop optimized
- ✅ **Dark Colors** - Easy on the eyes, professional appearance
- ✅ **Color-Coded Actions** - Blue (edit), Green (create), Red (delete), Amber (rename)
- ✅ **Modal Dialogs** - Confirmations and input forms
- ✅ **Status Feedback** - Real-time save confirmation
- ✅ **Icons** - Visual indicators for file types
- ✅ **Smooth Animations** - Polished interactions

### Developer Experience
- ✅ **No Build Process** - Tailwind CSS via CDN
- ✅ **Keyboard Shortcuts** - Ctrl+S to save, Escape to close modals
- ✅ **Keyboard Navigation** - Full keyboard support
- ✅ **CSRF Protection** - Secure form submissions
- ✅ **Path Security** - No directory traversal attacks
- ✅ **Easy Customization** - Tailwind utility classes

## 📱 Responsive Design

| Device | Breakpoint | Layout | Features |
|--------|-----------|--------|----------|
| Mobile | < 640px | Single column, stacked | Full functionality |
| Tablet | 640px - 1023px | Two columns | All features visible |
| Desktop | 1024px+ | Full-width | Optimal layout |

## 🎨 Color Scheme

```
🔵 Blue (#3B82F6)      → Edit, Save, Primary
🟢 Green (#10B981)     → Create operations
🟠 Amber (#F59E0B)     → Rename operations
🔴 Red (#EF4444)       → Delete operations
⚫ Gray (#F9FAFB-900)  → Neutral, backgrounds
```

## ⌨️ Keyboard Shortcuts

| Key | Action | Page |
|-----|--------|------|
| `Ctrl+S` / `Cmd+S` | Save file | Edit |
| `Escape` | Close modal | Both |
| `Tab` | Navigate | Both |
| `Enter` | Submit form | Modal |

## 📁 File Structure

```
file_editor/
├── migrations/              # Database migrations
├── templates/
│   └── file_editor/
│       ├── browser.html     # File browser with Tailwind CSS
│       └── edit.html        # Code editor with Tailwind CSS
├── admin.py                 # Django admin configuration
├── apps.py                  # App configuration
├── models.py               # Data models
├── urls.py                 # URL routing
├── utils.py                # Security utilities
├── views.py                # View functions
└── QUICK_START.md         # Quick start guide
```

## 🚀 Getting Started

### Installation

1. **Copy files** to your Django project:
   ```bash
   cp -r file_editor /path/to/your/django/project/
   ```

2. **Add to INSTALLED_APPS** in `settings.py`:
   ```python
   INSTALLED_APPS = [
       # ...
       'file_editor',
   ]
   ```

3. **Configure settings** in `settings.py`:
   ```python
   # Path to files root
   FILE_EDITOR_ROOT = '/path/to/files'
   
   # Optional: Max file size (default 1MB)
   FILE_EDITOR_MAX_SIZE = 1_000_000
   
   # Optional: Allowed extensions (empty = all)
   FILE_EDITOR_ALLOWED_EXTENSIONS = ['.py', '.txt', '.md', '.yml', '.yaml']
   
   # Optional: Follow symlinks (default False)
   FILE_EDITOR_FOLLOW_SYMLINKS = False
   ```

4. **Include URLs** in main `urls.py`:
   ```python
   from django.urls import path, include
   
   urlpatterns = [
       # ...
       path('syseditor/', include('file_editor.urls')),
   ]
   ```

5. **Run migrations**:
   ```bash
   python manage.py migrate file_editor
   ```

6. **Access** at:
   ```
   http://your-site/syseditor/files/
   ```

## 📖 Documentation

### Quick References
- **[QUICK_START.md](QUICK_START.md)** - User quick start guide
- **[STYLING_GUIDE.md](STYLING_GUIDE.md)** - Tailwind styling reference

### Detailed Guides
- **[TAILWIND_STYLING.md](../TAILWIND_STYLING.md)** - Complete styling documentation
- **[TAILWIND_UPDATE_SUMMARY.md](../TAILWIND_UPDATE_SUMMARY.md)** - Detailed update summary
- **[FILE_EDITOR_FEATURES.md](../FILE_EDITOR_FEATURES.md)** - Feature documentation
- **[BEFORE_AFTER_COMPARISON.md](../BEFORE_AFTER_COMPARISON.md)** - Visual comparison

## 🔒 Security

- **Staff-Only Access** - Requires admin authentication
- **CSRF Protection** - All forms protected with CSRF tokens
- **Path Traversal Prevention** - Directory escape protection
- **Symlink Blocking** - Optional symlink denial
- **File Size Limits** - Configurable max file size
- **Extension Whitelist** - Optional allowed file extensions
- **Atomic Operations** - Safe file saves with temp files
- **Confirmation Dialogs** - Confirm before destructive actions

## 🎯 API Reference

### Endpoints

#### Browse Files
```
GET /syseditor/files/
GET /syseditor/files/<path:subpath>/
```

#### Edit File
```
GET /syseditor/edit/<path:subpath>
POST /syseditor/edit/<path:subpath>
```

#### Create File
```
POST /syseditor/create-file/
POST /syseditor/create-file/<path:subpath>/
```

#### Create Folder
```
POST /syseditor/create-folder/
POST /syseditor/create-folder/<path:subpath>/
```

#### Rename
```
POST /syseditor/rename/<path:subpath>
```

#### Delete
```
POST /syseditor/delete/<path:subpath>
```

## 🧪 Testing

### Manual Testing
1. Create a test folder: `mkdir -p /tmp/test_files`
2. Set `FILE_EDITOR_ROOT = '/tmp/test_files'`
3. Create a test user and login
4. Test all operations:
   - Create file/folder
   - Navigate folders
   - Edit file
   - Save file
   - Rename
   - Delete

### Browser Testing
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

### Device Testing
- Mobile: 375px width
- Tablet: 768px width
- Desktop: 1920px width

## 🛠️ Customization

### Change Colors
Edit Tailwind config in template `<head>`:
```javascript
tailwind.config = {
    theme: {
        extend: {
            colors: {
                primary: '#YourColor',
            }
        }
    }
}
```

### Modify Spacing
Change utility class values:
- `px-4` → `px-6` (more padding)
- `py-2` → `py-3` (more vertical space)
- `gap-2` → `gap-4` (larger gaps)

### Add Dark Mode
Use `dark:` prefix in classes:
```html
<div class="bg-white dark:bg-gray-900">...</div>
```

## 📊 Browser Support

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | Latest | ✅ Full Support |
| Firefox | Latest | ✅ Full Support |
| Safari | Latest | ✅ Full Support |
| Edge | Latest | ✅ Full Support |
| Mobile Chrome | Latest | ✅ Full Support |
| iOS Safari | Latest | ✅ Full Support |
| IE 11 | - | ⚠️ Limited |

## 🚀 Performance

- **CSS Loading**: CDN-delivered Tailwind (cached globally)
- **JS Minimal**: Only modal and status management
- **File Size**: ~150KB CDN + small inline JS
- **Mobile**: Optimized for all screen sizes
- **Load Time**: < 1s on broadband

## 🐛 Troubleshooting

### Styles not loading?
```bash
# Clear browser cache
Ctrl+Shift+Delete  # Windows/Linux
Cmd+Shift+Delete   # Mac

# Refresh page
Ctrl+R or Cmd+R
```

### Modal not appearing?
- Check browser console for JS errors
- Verify CSRF token in page source
- Try different browser

### File not saving?
- Check file permissions
- Verify file size < limit
- Look at Django logs
- Check CSRF token

### Mobile layout broken?
- Clear zoom: Ctrl+0
- Check viewport meta tag
- Test in mobile browser

## 📝 Notes

- All file operations are logged in Django logs
- Deleted files cannot be recovered
- Large files (>1MB) cannot be edited in browser
- File permissions are preserved
- Symlinks can be blocked for security

## 📄 License

Same as Django project

## 👥 Contributors

- Tailwind CSS framework
- Django web framework
- Modern web standards

## 🎉 Version

**v2.0** - Tailwind CSS Redesign
- Modern UI with Tailwind CSS
- Fully responsive design
- Modal dialogs
- Keyboard shortcuts
- Enhanced UX

---

**Ready to use! Deploy with confidence.** 🚀
