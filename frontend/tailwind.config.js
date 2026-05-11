/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{vue,js,ts}'],
  theme: {
    extend: {
      colors: {
        primary: { 50:'#EBF5FB', 100:'#D6EAF8', 200:'#AED6F1', 300:'#85C1E9', 400:'#5DADE2', 500:'#2E86C1', 600:'#2471A3', 700:'#1A5276', 800:'#154360', 900:'#0D2B3E' },
        medical: { green:'#1E8449', red:'#C0392B', orange:'#D35400', yellow:'#F39C12' }
      }
    }
  },
  plugins: []
}
