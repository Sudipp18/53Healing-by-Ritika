/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./**/*.html",
    "./**/*.js",
  ],
  theme: {
    extend: {
      colors: {
        'brand-primary': 'var(--color-brand-primary)',
        'brand-primary-dark': 'var(--color-brand-primary-dark)',
        'surface-base': 'var(--color-surface-base)',
        'surface-card': 'var(--color-surface-card)',
        'text-heading': 'var(--color-text-heading)',
        'text-body': 'var(--color-text-body)',
        'accent-gold': 'var(--color-accent-gold)',
      },
      fontFamily: {
        // May need swapping once confirmed via browser dev tools.
        // Plus Jakarta Sans or Poppins are close candidates based on the reference.
        sans: ['"Plus Jakarta Sans"', 'ui-sans-serif', 'system-ui', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Roboto', 'Helvetica Neue', 'Arial', 'sans-serif'],
      },
      boxShadow: {
        'card': '0 10px 40px -10px rgba(31, 87, 71, 0.08)',
      },
      borderRadius: {
        'card': '1.5rem', // ~24px
      },
    },
  },
  plugins: [],
}
