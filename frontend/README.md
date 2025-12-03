# Math Animation Platform - Frontend

Next.js frontend for the math animation learning platform.

## Setup

1. **Install dependencies:**
```bash
npm install
# or
yarn install
# or
pnpm install
```

2. **Set environment variables:**
Create a `.env.local` file:
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

3. **Run the development server:**
```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Features

- **Topic Browsing**: Browse all available math topics
- **Category Filtering**: Filter by category (calculus, algebra, geometry, etc.)
- **Search**: Search topics by name or description
- **Video Player**: Watch Manim-generated animations
- **Quality Selection**: Choose video quality (low, medium, high)
- **Responsive Design**: Works on mobile, tablet, and desktop

## Components

### UI Components (shadcn/ui)
- `Button` - Styled button component
- `Card` - Card container with header, content, footer
- `Input` - Text input field
- `Tabs` - Tab navigation
- `Accordion` - Collapsible content
- `Badge` - Category labels
- `Label` - Form labels

### Custom Components
- `Navbar` - Top navigation bar with search
- `TopicCard` - Card displaying topic information
- `VideoPlayer` - Video player with loading states

## Project Structure

```
frontend/
├── app/
│   ├── layout.tsx          # Root layout
│   ├── page.tsx             # Home page
│   ├── topics/[id]/page.tsx # Topic detail page
│   └── globals.css          # Global styles
├── components/
│   ├── ui/                  # shadcn/ui components
│   ├── Navbar.tsx
│   ├── TopicCard.tsx
│   └── VideoPlayer.tsx
├── lib/
│   ├── api.ts               # API client
│   └── utils.ts             # Utility functions
└── package.json
```

## Building for Production

```bash
npm run build
npm start
```

## Technologies

- **Next.js 14** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI component library
- **Radix UI** - Accessible primitives

