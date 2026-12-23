---
name: nextjs-setup
description: Set up a new Next.js 15 project with TypeScript, Tailwind, Turbopack, and shadcn/ui configuration. Includes optimized create-next-app flags and post-installation setup.
version: 1.0.0
---

# Next.js 15 Project Setup

Quickly scaffold a production-ready Next.js 15 project with best practices.

## Installation Command

```bash
npx create-next-app@latest [app-name] --typescript --eslint --tailwind --turbopack --app --import-alias "@/*" --src-dir --skip-install --use-pnpm --yes && \
cd [app-name] && \
pnpm add react@latest react-dom@latest && \
pnpm add code-inspector-plugin -D
```

## Configuration Flags

- `--typescript` - TypeScript support
- `--eslint` - ESLint configuration
- `--tailwind` - Tailwind CSS pre-configured
- `--turbopack` - Fast Rust-based bundler
- `--app` - App Router (recommended)
- `--import-alias "@/*"` - Clean import paths
- `--src-dir` - Source files in /src directory
- `--skip-install` - Manual dependency installation
- `--use-pnpm` - Use pnpm package manager
- `--yes` - Accept all defaults

## Post-Installation

### Install Latest React
```bash
pnpm add react@latest react-dom@latest
```

### Add Code Inspector (Dev Tool)
```bash
pnpm add code-inspector-plugin -D
```

### Initialize shadcn/ui
```bash
echo "neutral" | pnpm dlx shadcn@canary init
```

This auto-selects the "neutral" color theme.

## Usage

Replace `[app-name]` with your project name:
```bash
# Example:
npx create-next-app@latest my-app --typescript...
```

## Workflow

1. Run installation command
2. Install latest React dependencies
3. Add dev tooling
4. Initialize shadcn/ui if needed
5. Start development server: `pnpm dev`
