# Framer Website Code Extraction

## Overview

This directory contains the extracted frontend code from the Framer website at **https://breezy-grammar-083573.framer.app/**

The website is for **Farther West Co**, a western-inspired clothing brand.

## Contents

### 📄 Main Files

- **`index.html`** - The complete HTML source code (589 KB)
  - Contains all the structure and embedded content
  - Includes inline CSS and JavaScript
  - References external resources from Framer's CDN

### 📁 CSS Directory (`css/`)

Contains 7 extracted inline CSS files:

1. **`inline_styles_1.css`** (12.8 KB) - Font-face declarations for custom fonts
2. **`inline_styles_2.css`** (224 bytes) - Additional styling
3. **`inline_styles_3.css`** (133 KB) - **Main stylesheet** with all component styles
4. **`inline_styles_4.css`** (96 bytes) - Supplementary styles
5. **`inline_styles_5.css`** (597 bytes) - Additional styles
6. **`inline_styles_6.css`** (597 bytes) - Additional styles
7. **`inline_styles_7.css`** (597 bytes) - Additional styles

### 📁 JavaScript Directory (`js/`)

Contains 10 extracted inline JavaScript files:

1. **`inline_script_1.js`** - Framer editor bar initialization
2. **`inline_script_2.js`** - Configuration and setup
3. **`inline_script_3.js`** - Page metadata
4. **`inline_script_4.js`** - Framer runtime configuration
5. **`inline_script_5.js`** (10.7 KB) - **Main application logic**
6. **`inline_script_6.js`** - Additional functionality
7. **`inline_script_7.js`** - Helper functions
8. **`inline_script_8.js`** - Event handlers
9. **`inline_script_9.js`** - Analytics and tracking
10. **`inline_script_10.js`** - Initialization code

### 📄 External Resources

**`external_resources.txt`** - List of all external dependencies:
- **Font files**: 40+ WOFF2 font files from Framer's CDN
  - Inter font family (various weights and styles)
  - COWBOY WILDWEST Regular font
- **No external CSS files** (all styles are inline)
- **No external JS files** (all scripts are inline)

## Technical Details

### Framework
- **Built with**: Framer (version 504870a)
- **Architecture**: Single-page application with embedded resources
- **Rendering**: Client-side React-based rendering

### Fonts Used
- **COWBOY WILDWEST Regular** - Custom western-style font
- **Inter** - Modern sans-serif font family
  - Weights: 400, 500, 600, 700
  - Styles: Normal and Italic
  - Multiple unicode ranges for international support

### Key Features
- Responsive design with mobile-first approach
- Custom animations and transitions
- Product showcase sections
- FAQ accordion
- Newsletter signup
- Footer with multiple sections

## Important Notes

### ⚠️ Limitations

1. **This is NOT a standalone website** - The code relies heavily on Framer's infrastructure:
   - Dynamic content loading from Framer's servers
   - Framer's JavaScript runtime
   - External font files from Framer's CDN
   - Image assets hosted on Framer's CDN

2. **External Dependencies**:
   - All images are loaded from `framerusercontent.com`
   - All fonts are loaded from `framerusercontent.com`
   - The site requires internet connection to display properly

3. **Cannot be self-hosted easily** - To make this work independently, you would need to:
   - Download all font files
   - Download all image assets
   - Modify all URLs to point to local files
   - Potentially rebuild the Framer runtime

### ✅ What You Can Do

1. **Study the code structure** - Learn how Framer builds websites
2. **Extract design patterns** - See how components are styled
3. **Analyze the CSS** - Understand the styling approach
4. **Review the JavaScript** - Learn about the application logic
5. **Reference the HTML structure** - Use as a template for similar layouts

### 🔄 To Use This Code

If you want to create a working version:

**Option 1: Use Framer (Recommended)**
- Import the design into Framer
- Customize and publish through Framer's platform

**Option 2: Recreate Manually**
- Use the HTML structure as a reference
- Rewrite the CSS for your own framework
- Rebuild the functionality with your preferred JavaScript library
- Download and host all assets yourself

**Option 3: Extract Assets**
- Download all images from the URLs in the HTML
- Download all fonts from the URLs in `external_resources.txt`
- Update all URLs in the HTML to point to local files
- Host on a web server

## Website Content

The website includes:
- **Header**: Navigation with logo and menu items
- **Hero Section**: Large banner with "FARTHER WEST CO" branding
- **Product Collections**:
  - "RAISE HELL" collection
  - "WESTERN BABES" collection
  - Best sellers section
- **FAQ Section**: Expandable questions and answers
- **Features**: Free shipping, secure checkout, money-back guarantee
- **Footer**: Shop links, important info, contact details
- **Newsletter**: Email signup form

## License & Copyright

This code is extracted from a Framer-built website. All rights belong to:
- **Website Owner**: Farther West Co
- **Platform**: Framer (https://www.framer.com/)

This extraction is for **educational and reference purposes only**.

---

**Extracted on**: November 1, 2025  
**Source URL**: https://breezy-grammar-083573.framer.app/  
**File Size**: 589 KB (HTML)
