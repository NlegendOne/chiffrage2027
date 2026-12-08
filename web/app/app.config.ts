export default defineAppConfig({
  ui: {
    colors: { primary: 'encre', neutral: 'slate' },
    icons: { light: 'i-lucide-sun', dark: 'i-lucide-moon' },
    tooltip: {
      slots: {
        content: 'h-auto max-w-80 items-start whitespace-normal px-3 py-2.5 text-sm leading-relaxed',
        text: 'whitespace-normal'
      }
    },
    button: { defaultVariants: { size: 'lg' } }
  }
})
