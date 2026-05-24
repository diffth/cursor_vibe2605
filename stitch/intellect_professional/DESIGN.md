---
name: Intellect Professional
colors:
  surface: '#fbf9f8'
  surface-dim: '#dcd9d9'
  surface-bright: '#fbf9f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f2'
  surface-container: '#f0eded'
  surface-container-high: '#eae8e7'
  surface-container-highest: '#e4e2e1'
  on-surface: '#1b1c1c'
  on-surface-variant: '#454651'
  inverse-surface: '#303030'
  inverse-on-surface: '#f3f0f0'
  outline: '#767683'
  outline-variant: '#c6c5d3'
  surface-tint: '#4957ac'
  primary: '#19287d'
  on-primary: '#ffffff'
  primary-container: '#334195'
  on-primary-container: '#a9b4ff'
  inverse-primary: '#bbc3ff'
  secondary: '#2a628f'
  on-secondary: '#ffffff'
  secondary-container: '#98cbfe'
  on-secondary-container: '#195683'
  tertiary: '#2e3338'
  on-tertiary: '#ffffff'
  tertiary-container: '#444a4f'
  on-tertiary-container: '#b4b9bf'
  error: '#C23934'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dee0ff'
  primary-fixed-dim: '#bbc3ff'
  on-primary-fixed: '#000f5d'
  on-primary-fixed-variant: '#303f93'
  secondary-fixed: '#cee5ff'
  secondary-fixed-dim: '#98cbfe'
  on-secondary-fixed: '#001d33'
  on-secondary-fixed-variant: '#014a76'
  tertiary-fixed: '#dee3e9'
  tertiary-fixed-dim: '#c2c7cd'
  on-tertiary-fixed: '#171c21'
  on-tertiary-fixed-variant: '#42474c'
  background: '#fbf9f8'
  on-background: '#1b1c1c'
  surface-variant: '#e4e2e1'
  surface-alt: '#F4F4F4'
  success: '#2D8A5B'
  warning: '#DD7A01'
typography:
  headline-xl:
    fontFamily: Public Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Public Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Public Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
  headline-lg-mobile:
    fontFamily: Public Sans
    fontSize: 22px
    fontWeight: '700'
    lineHeight: 28px
  body-lg-mobile:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  base: 8px
  xs: 4px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  container-margin: 16px
  gutter: 12px
---

## Brand & Style

The design system is anchored in the concepts of authority, precision, and educational rigor. Designed for a professional quiz application, it avoids the whimsical or overly gamified tropes of the genre in favor of a **Corporate Modern** aesthetic. This approach fosters a sense of trust and achievement, making it suitable for professional certifications, skill assessments, and academic testing.

The visual language is characterized by structural clarity, ample whitespace, and a focused color palette. It prioritizes the user's cognitive load, ensuring that the interface never distracts from the content of the questions. The result is a high-performance environment that feels reliable, objective, and sophisticated.

## Colors

The palette is derived from deep, institutional blues that evoke stability and expertise. The **Primary** navy blue is the dominant color for call-to-action elements and brand identifiers. The **Secondary** steel blue provides a softer alternative for secondary actions and iconography.

Neutral tones play a critical role in the mobile experience. `#F4F4F4` is utilized as the primary background to reduce eye strain, while `#E6EBF1` serves as a subtle divider or container background to create hierarchy without the need for heavy borders. Text is strictly rendered in `#333333` to ensure optimal contrast and readability across various mobile screen brightness levels.

## Typography

This design system utilizes **Public Sans** for headings to project an institutional and clear tone. For body text and interactive elements, **Inter** is employed for its exceptional legibility on small screens and systematic, utilitarian feel.

Hierarchy is strictly enforced through weight and scale. Question text should always utilize `body-lg` or `body-lg-mobile` to ensure it is the most prominent element on the screen. `label-md` is reserved for metadata, such as question counts or timer information, and is often presented in uppercase to differentiate it from body content.

## Layout & Spacing

The layout follows a fluid 8pt grid system optimized for mobile-first delivery. On mobile devices, a 4-column grid is used with `16px` outer margins. For tablet and desktop, the system scales to a 12-column grid with a maximum content width of 1200px.

Spacing is used to group related concepts—for instance, a `12px` (sm) gap between a question and its answers, while a `32px` (xl) gap separates the content area from the primary action buttons at the bottom of the screen. This rhythmic spacing ensures the quiz interface feels organized and rhythmic rather than cluttered.

## Elevation & Depth

Visual depth in the design system is achieved through **Tonal Layers** rather than heavy shadows. This maintains a clean, modern aesthetic that feels "built-in" to the device.

- **Level 0 (Base):** The main background using `#F4F4F4`.
- **Level 1 (Surface):** White cards (`#FFFFFF`) used for questions and inputs. These use a very soft, high-diffusion shadow (0px 4px 12px rgba(0,0,0,0.05)) to suggest they sit just above the base.
- **Level 2 (Active/Overlay):** Modals and drawers use a slightly more pronounced shadow and a 20% opacity black backdrop blur to focus the user's attention.

Interactive states (hover/press) are indicated by subtle shifts in background color (e.g., `#E6EBF1`) rather than changes in elevation, keeping the experience grounded.

## Shapes

The design system employs **Soft** roundedness (`0.25rem` or `4px`). This subtle rounding strikes a balance between the rigid professionalism of sharp corners and the overly casual nature of pill shapes. 

Buttons and input fields use a consistent `4px` radius. For larger elements like quiz result cards or featured containers, the `rounded-lg` (`8px`) token may be used to provide a slightly softer visual container that feels inviting without losing its professional edge.

## Components

### Buttons
Primary buttons use the solid Primary Blue (`#334195`) with white text. Secondary buttons use an outline style with the Primary Blue border and text. On mobile, buttons should be full-width (block level) to provide a large tap target.

### Quiz Choice Chips
Answer choices should be presented as large, tappable surfaces. In their default state, they feature a 1px border of `#E6EBF1`. When selected, the border thickens and changes to Primary Blue, with a light tint of the Primary color as the background fill.

### Input Fields
Forms and text inputs utilize a white background with a subtle `#333333` border at 10% opacity. Upon focus, the border transitions to Primary Blue. Labels are always positioned above the input for maximum clarity on narrow screens.

### Progress Indicators
A thin, linear progress bar is used at the top of the viewport. It uses `#E6EBF1` as the track and the Primary Blue as the fill, providing a constant but non-distracting indicator of quiz completion.

### Cards
Cards are the primary container for questions. They should feature `16px` of internal padding and the `rounded-lg` corner radius to distinguish them clearly from the background.